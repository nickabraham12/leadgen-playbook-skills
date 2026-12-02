# leadgen.io playbook skills

This repository holds outbound playbooks packaged as skills. Each folder under `skills/` is one self-contained skill with a `SKILL.md` and a `references/` folder.

## If someone opened this folder to run a campaign

1. If there is no `outbound-profile.md` in the working directory, or the person says "set me up" or is not sure where to start, read `skills/outbound-setup/SKILL.md` and follow it.
2. If they name a play, read `skills/<play>/SKILL.md` and follow it. The plays are: `name-drop-method`, `lookalike-list-builders`, `website-visitor-outreach`, `content-engagement`, `hiring-signal-outreach`, `competitor-page-followers`, `local-business-outreach`, `partnership-engine`, `re-engagement-campaigns`.
3. Paths inside a skill such as `references/setup.md` are relative to that skill's folder.

Working files (`outbound-profile.md`, `master-leads.csv`, campaign packs) belong in the person's working directory and are git-ignored.

## If someone is editing the skills

- The files in `shared/` are the source for the four reference files every skill carries (`setup.md`, `list-builders.md`, `sequencers.md`, `copy-rules.md`). Edit them in `shared/`, then run `python3 scripts/sync_shared.py`. Do not edit the copies under `skills/*/references/`.
- `python3 scripts/sync_shared.py --check` confirms the copies are current.
- `python3 scripts/package_skills.py` writes one zip per skill to `dist/`.
- Play-specific instructions live only in that play's `SKILL.md`.
