---
name: outbound-setup
description: Set up a person's outbound profile (list builder, sequencer, email validation, offer, sender) and recommend which leadgen.io outbound playbook to run first. Use this whenever someone has just installed these playbook skills, says "set me up", "get started", "which playbook should I run", "what cold outbound campaign should I launch", asks to change their saved stack or offer, or wants a cold email or outbound campaign but has not said which play. Also use it when another playbook skill needs a profile and none exists yet.
---

# Outbound setup

This is the front door to the playbook skills. It does two things: saves the person's stack and offer once so no other skill has to ask again, and helps them choose a play.

## 1. Build or update the profile

Read `references/setup.md` and follow it. It covers checking for a saved `outbound-profile.md`, detecting connected tools, the questions to ask, and the file to save.

If the person came here to change something ("we switched to Instantly", "new offer"), update only those fields and keep the rest.

## 2. Recommend a play

Once the profile exists, recommend one play to start with and name one or two to add later. Use the table, the person's stack and what they told you about their situation. Give the reason in a sentence; do not list all nine.

| Play | Skill | Best when | Needs |
|---|---|---|---|
| Re-Engagement Campaigns | `re-engagement-campaigns` | They have a CRM with no-shows, closed-lost or stalled deals. The easiest place to start. | CRM export, email validation |
| Lookalike List Builders | `lookalike-list-builders` | They know their best customer and standard industry filters are too broad. | Lookalike tool, people search |
| Competitor Page Followers | `competitor-page-followers` | There is a competitor or an ecosystem tool whose LinkedIn followers are their buyers. Works even without much proof. | Follower export |
| Hiring Signal Outreach | `hiring-signal-outreach` | Their service replaces or complements a hire, or they are recruiters. | Job post search, people search |
| Local Business Outreach | `local-business-outreach` | They sell to local businesses in their own city. | Local business data, ideally phones |
| Website Visitor Outreach | `website-visitor-outreach` | Their site gets real traffic and they want an always-on signal. | Visitor ID script, enrichment |
| Content Engagement | `content-engagement` | 5 to 10 creators in their niche have their buyers in the comments. | Post engager scraping |
| Name-Drop Method | `name-drop-method` | A campaign already works and they want a lift from personalization. An add-on, not a first campaign. | People search by seniority |
| Partnership Engine | `partnership-engine` | Lead flow is already covered (10 to 20 calls a week) and the offer is high-ticket. Not a first campaign. | Lookalike tool, people search |

Rules of thumb from the playbooks:

- If they have past prospects sitting in a CRM, start with re-engagement. The list is warm and nothing needs to be bought.
- If the offer is unproven, competitor page followers is forgiving because the call-out does the work.
- Name-drop and partnership engine come after a working campaign. Say so if someone wants to start there.
- If their stack is missing the capability a play needs, say what is missing before they commit to it. `references/list-builders.md` has the capability table.

## 3. Hand off

When they pick a play, use that play's skill. If it is not installed, tell them which skill to add. The profile you saved is what it will read first.
