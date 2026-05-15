# Qanot Skills Registry

Official **skill** registry for [Qanot AI](https://github.com/QANOT/qanot).

Skills are agentskills.io-compliant `SKILL.md` bundles — **pure markdown,
no code**. They teach the agent reusable workflows ("how to write a
sales report", "Uzbekistan VAT calculation"). Different from
[QanotHub plugins](https://github.com/QANOT/qanot-plugins) which are
Python code integrations.

## Install a skill

```bash
qanot skill search vat
qanot skill install vat-calculation-uz
qanot skill list
qanot skill verify          # check integrity hashes
```

Skills auto-load from `workspace/skills/` — no config change needed.

## Browse

See [INDEX.md](INDEX.md) for the full catalogue (generated).

## Trust tiers

| Tier | Meaning | Install |
|------|---------|---------|
| ✅ `official` | Authored by Qanot AI, in this repo | direct |
| 🔹 `community` | PR-reviewed, merged | direct |
| ⚠️ `unverified` | Not reviewed | needs `--allow-unverified` |

## Security

- Every skill is validated (strict frontmatter) and security-scanned
  (prompt-injection / exfil / destructive patterns) in CI **and** again
  on the client at install time. A `DANGEROUS` verdict blocks the merge
  and the install.
- `scripts/` is stripped on install by default. Opt in with
  `--with-scripts` only for skills you've personally reviewed.
- Integrity: each entry pins a git commit + a SHA256 of the canonical
  (no-scripts) bundle. The client re-verifies on install and hard-fails
  on mismatch.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). TL;DR: add
`skills/<name>/{SKILL.md,skill.json}`, open a PR — CI validates,
scans, and regenerates the index for you.
