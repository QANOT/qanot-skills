#!/usr/bin/env python3
"""Generate index.json + INDEX.md from skills/*/skill.json.

asdf-style: contributors only ever touch their own
``skills/<name>/{SKILL.md,skill.json}``. This script (run in CI on every
PR + on main) regenerates the machine index and the human catalogue so
the index is never hand-edited and PRs never conflict on it.

For each skill it:
  1. validates skill.json shape (required fields, tier enum)
  2. validates SKILL.md via qanot.skills.spec.parse_skill_file (when the
     qanot package is importable — in CI we `pip install qanot`)
  3. scans the bundle via qanot.skills.guard.scan_skill_bundle and
     FAILS the build on a DANGEROUS verdict
  4. stamps the current git commit SHA + a deterministic content sha256
     into the index entry (the integrity primitives)

Exit non-zero on any validation/scan failure so CI blocks the merge.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"
INDEX_JSON = REPO / "index.json"
INDEX_MD = REPO / "INDEX.md"

VALID_TIERS = ("official", "community", "unverified")
REQUIRED_META = ("name", "description", "version", "tier")


def _git_commit() -> str:
    try:
        out = subprocess.run(
            ["git", "-C", str(REPO), "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=10,
        )
        return out.stdout.strip() if out.returncode == 0 else ""
    except Exception:
        return ""


def _content_hash(skill_dir: Path) -> str:
    """Hash the CANONICAL install artifact = the default (no-scripts)
    bundle. Must match qanot.skills.registry.compute_skill_hash applied
    to a default `qanot skill install` (which strips .git, skill.json,
    and scripts/). `--with-scripts` installs a different artifact and
    deliberately skip the integrity match on the client side.
    """
    hasher = hashlib.sha256()
    files = sorted(
        f for f in skill_dir.rglob("*")
        if f.is_file()
        and ".git" not in f.parts
        and "scripts" not in f.parts
        and f.name not in ("skill.json", "skills.lock.json")
    )
    for fpath in files:
        rel = str(fpath.relative_to(skill_dir))
        hasher.update(rel.encode("utf-8"))
        hasher.update(fpath.read_bytes())
    return hasher.hexdigest()


def _validate_meta(name: str, meta: dict) -> list[str]:
    errs: list[str] = []
    for k in REQUIRED_META:
        if not meta.get(k):
            errs.append(f"{name}: missing required field '{k}'")
    if meta.get("tier") and meta["tier"] not in VALID_TIERS:
        errs.append(
            f"{name}: tier '{meta['tier']}' not in {VALID_TIERS}"
        )
    if meta.get("name") and meta["name"] != name:
        errs.append(
            f"{name}: skill.json name '{meta['name']}' != directory '{name}'"
        )
    return errs


def _spec_and_scan(skill_dir: Path) -> list[str]:
    """Strict validation + security scan via the qanot package.

    Skipped with a warning when qanot isn't importable (local dev without
    `pip install qanot`); CI installs it so the gate is real there.
    """
    try:
        from qanot.skills.spec import SkillSpecError, parse_skill_file
        from qanot.skills.guard import Verdict, scan_skill_bundle
    except Exception:
        print(f"  ! qanot not importable — skipping spec+scan for {skill_dir.name}")
        return []
    errs: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: SKILL.md missing"]
    try:
        parse_skill_file(skill_md)
    except SkillSpecError as exc:
        errs.append(f"{skill_dir.name}: SKILL.md spec error: {exc}")
        return errs
    scan = scan_skill_bundle(skill_dir)
    if scan.verdict == Verdict.DANGEROUS:
        errs.append(
            f"{skill_dir.name}: security scan DANGEROUS\n"
            + scan.to_summary(limit=5)
        )
    return errs


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("no skills/ directory", file=sys.stderr)
        return 1

    commit = _git_commit()
    git_url = "https://github.com/QANOT/qanot-skills.git"

    entries: list[dict] = []
    all_errs: list[str] = []

    for skill_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        name = skill_dir.name
        meta_path = skill_dir / "skill.json"
        if not meta_path.is_file():
            all_errs.append(f"{name}: skill.json missing")
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            all_errs.append(f"{name}: skill.json invalid JSON: {exc}")
            continue

        all_errs.extend(_validate_meta(name, meta))
        all_errs.extend(_spec_and_scan(skill_dir))

        entries.append({
            "name": name,
            "description": meta.get("description", ""),
            "version": meta.get("version", "0.1.0"),
            "author": meta.get("author", ""),
            "category": meta.get("category", ""),
            "tags": meta.get("tags", []),
            "tier": meta.get("tier", "community"),
            "min_qanot_version": meta.get("min_qanot_version", ""),
            "license": meta.get("license", ""),
            "git_url": git_url,
            "subdir": f"skills/{name}",
            "commit": commit,
            "sha256": _content_hash(skill_dir),
        })

    if all_errs:
        print("BUILD FAILED — validation errors:", file=sys.stderr)
        for e in all_errs:
            print(f"  - {e}", file=sys.stderr)
        return 1

    index = {
        "version": 1,
        "generated_at": subprocess.run(
            ["date", "-u", "+%Y-%m-%dT%H:%M:%SZ"],
            capture_output=True, text=True,
        ).stdout.strip(),
        "registry": "qanot-skills",
        "skills": entries,
    }
    INDEX_JSON.write_text(
        json.dumps(index, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # Human catalogue grouped by category.
    by_cat: dict[str, list[dict]] = {}
    for e in entries:
        by_cat.setdefault(e["category"] or "other", []).append(e)
    lines = [
        "# Qanot Skills Registry",
        "",
        f"{len(entries)} skill(s). Install: `qanot skill install <name>`",
        "",
    ]
    for cat in sorted(by_cat):
        lines.append(f"## {cat}")
        lines.append("")
        for e in sorted(by_cat[cat], key=lambda x: x["name"]):
            tier = e["tier"]
            badge = "✅" if tier == "official" else (
                "⚠️" if tier == "unverified" else "🔹"
            )
            lines.append(f"- {badge} **{e['name']}** — {e['description']}")
        lines.append("")
    INDEX_MD.write_text("\n".join(lines), encoding="utf-8")

    print(f"OK: {len(entries)} skills → index.json + INDEX.md")
    print(f"   commit={commit[:12] or '(none — run inside git)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
