# leadgen.io playbook skills

The nine outbound playbooks from [leadgen.io/playbooks](https://leadgen.io/playbooks), packaged as skills your AI agent can run.

Give a skill to your agent and it will:

1. Ask what you use to build lists, what you use to send, and what you sell.
2. Pull the leads for that play on your list builder.
3. Rewrite the playbook's copy around your offer.
4. Draft the campaign in your sequencer, ready for you to review and launch.

Nothing is tied to one vendor. If your tools are connected to the agent, it runs them. If they are not, it gives you the exact filters to run and a campaign pack (lead file, sequence, setup steps) to paste in.

## The plays

| Skill | What it does | Good first campaign? |
|---|---|---|
| [`re-engagement-campaigns`](skills/re-engagement-campaigns/SKILL.md) | Emails your no-shows, closed-lost and stalled deals with a short 1:1 note | Yes, the easiest start |
| [`competitor-page-followers`](skills/competitor-page-followers/SKILL.md) | Targets followers of a competitor's or ecosystem tool's LinkedIn page with an "I saw you follow X" opener | Yes |
| [`lookalike-list-builders`](skills/lookalike-list-builders/SKILL.md) | Finds companies that look like your best customer and split tests niche vs general copy | Yes |
| [`hiring-signal-outreach`](skills/hiring-signal-outreach/SKILL.md) | Reaches decision makers at companies that just posted a relevant job | Yes |
| [`local-business-outreach`](skills/local-business-outreach/SKILL.md) | City-based lists and an "I'm nearby" opener for local businesses | Yes, if you sell locally |
| [`website-visitor-outreach`](skills/website-visitor-outreach/SKILL.md) | Filters identified website visitors to your ICP and routes them to phone, email or LinkedIn | As a background signal |
| [`content-engagement`](skills/content-engagement/SKILL.md) | Scrapes weekly engagers on creators in your niche and refills a campaign | As a background signal |
| [`name-drop-method`](skills/name-drop-method/SKILL.md) | Adds a line naming a relevant senior colleague to lift replies | No, add to a working campaign |
| [`partnership-engine`](skills/partnership-engine/SKILL.md) | Recruits adjacent providers into a referral partnership | No, once lead flow is covered |

Plus [`outbound-setup`](skills/outbound-setup/SKILL.md), which saves your stack and offer once and recommends where to start.

## Install

Pick whichever matches how you use Claude. Replace `YOUR-ORG` with the GitHub account this repository lives under.

**Claude Code, as a plugin (all skills)**

```
/plugin marketplace add YOUR-ORG/leadgen-playbook-skills
/plugin install leadgen-playbooks@leadgen-playbooks
```

**Claude Code, clone and go**

```
git clone https://github.com/YOUR-ORG/leadgen-playbook-skills
cd leadgen-playbook-skills
claude
```

Then say "set me up". The `CLAUDE.md` in this folder points the agent at the skills.

**Claude Code, single skills**

Copy any folder from `skills/` into `~/.claude/skills/`. Each skill is self-contained.

**Claude desktop or web app**

Run `python3 scripts/package_skills.py`, then upload the zips you want from `dist/` under Settings, Skills.

**Other agents**

Each skill is a folder of plain markdown. Point your agent at `skills/<play>/SKILL.md`.

## Use

Start with:

> Set me up for outbound.

It asks about your stack and offer and saves `outbound-profile.md` in your working folder. Every play reads that file, so you answer once. Then ask for a play:

> Run the hiring signal play for our SDR outsourcing offer.

> Re-engage my closed-lost deals from HubSpot.

> Build a lookalike campaign from acme.com.

### What you get back

- A validated lead file for the play.
- Copy written for your offer, with the split-test variants the play calls for.
- A draft campaign in your sequencer, or a campaign pack to paste in.
- A short handoff: counts, what to check, and when to run the play again.

### What it will not do

- Launch a campaign. Drafts only; you press send.
- Spend credits without telling you how many records are involved.
- Invent proof, results or client names that are not in your profile.
- Send to an email that has not been validated.

## Connecting your tools

The skills work best when your list builder, sequencer and email validator are connected to your agent, usually as MCP servers or connectors. Check each vendor's documentation for how. Without connections the skills still run in guided mode and hand you files and steps.

## Repository layout

```
skills/<play>/SKILL.md          the play itself
skills/<play>/references/       shared references, copied in so each skill stands alone
shared/                         the source for those shared references
scripts/sync_shared.py          copies shared/ into every skill
scripts/package_skills.py       zips each skill into dist/
.claude-plugin/                 plugin and marketplace manifests for Claude Code
```

To change how every play handles setup, list building, copy or sequencers, edit the file in `shared/` and run `python3 scripts/sync_shared.py`.

## Where the plays come from

Each skill is built from the playbook page and walkthrough video on leadgen.io, linked at the top of its `SKILL.md`. Where a playbook leaves something open, such as follow-up cadence, the skill says it is using a default.

Would you rather have this run for you? [Book a call at leadgen.io](https://leadgen.io).
