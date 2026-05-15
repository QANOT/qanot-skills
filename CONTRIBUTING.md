# Contributing a Skill

A skill is a directory under `skills/` with two files. You never edit
`index.json` — CI generates it.

## 1. Create the bundle

```
skills/<your-skill-name>/
  SKILL.md      # required — agentskills.io frontmatter + markdown body
  skill.json    # required — registry metadata
  references/   # optional — extra markdown the skill links to
```

Scaffold locally:

```bash
qanot skill new my-skill-name
```

### SKILL.md

agentskills.io spec. Frontmatter MUST have `name` (kebab-case, equals
the directory name, ≤64 chars) and `description` (≤1024 chars, say WHAT
it does and WHEN to use it — this is what the agent matches on).

```markdown
---
name: my-skill-name
description: "What it does and when the agent should use it."
metadata:
  version: 1.0.0
  author: yourhandle
---

# My Skill

Step-by-step instructions for the agent. Pure markdown. No code.
```

### skill.json

```json
{
  "name": "my-skill-name",
  "description": "Short description",
  "version": "1.0.0",
  "author": "yourhandle",
  "category": "finance",
  "tags": ["uzbekistan", "relevant", "tags"],
  "tier": "community",
  "min_qanot_version": "2.0.0",
  "license": "MIT"
}
```

`name` must equal the directory name. `tier` is `community` for
contributed skills (maintainers set `official` for in-house ones).

## 2. Open a PR

CI will automatically:

1. Validate `SKILL.md` against the strict spec parser.
2. Security-scan every text file (prompt-injection, exfil, destructive
   patterns). **A `DANGEROUS` verdict fails the PR.**
3. Regenerate `index.json` + `INDEX.md` and commit them back to your
   branch — do not edit those files yourself.

A maintainer reviews the markdown diff (small, by design) and merges.

## Security rules

- **No `scripts/` unless essential.** Markdown skills shouldn't ship
  executables. If present, scripts are stripped on install by default —
  most users will never run them.
- No prompt-injection phrasing, no `curl … | bash`, no `npx -y`,
  no instructions that exfiltrate env/secrets. The scanner catches the
  common patterns; obvious abuse is rejected on sight.
- No invented credentials, INN, or legal guarantees in the body.

## What gets rejected

- `name` ≠ directory name
- Missing/oversized `description`
- `DANGEROUS` scanner verdict
- Bundle > 50 files or > 1 MiB
- Non-UTF-8 files
