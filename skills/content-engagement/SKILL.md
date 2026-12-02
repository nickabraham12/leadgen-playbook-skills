---
name: content-engagement
description: Run the leadgen.io Content Engagement playbook on any stack. Picks creators whose audience is the ICP, scrapes the people engaging with their posts each week, dedupes into a master database, excludes competitors, enriches and validates, writes intent-based copy for the person's offer, and drafts a weekly-refilled campaign in their sequencer. Use whenever someone wants to target people who like or comment on LinkedIn posts, engagers of creators or influencers in their niche, a "post engagers" or social signal campaign, or a list refreshed weekly from content engagement.
---

# Content Engagement

Source playbook: https://leadgen.io/playbooks/content-engagement-playbook

Engagement is intent. Someone who keeps liking and commenting on posts about a topic is thinking about that topic now. Scrape the engagers on a handful of relevant creators every week, clean and filter them, and refill a campaign that speaks to the interest without revealing where you saw it.

## When it fits

There are 5 to 10 creators whose audience is the ICP, and engaging with them implies real interest in the niche. Expect competitors among the engagers; step 2 deals with them.

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- 5 to 10 creators. If the person is unsure, ask who their buyers follow on the topic, and suggest candidates for them to confirm. Prefer creators whose content is about the problem the offer solves over big general accounts, where engagement says little.
- A list of competitors.
- The `{topic}` those creators post about, the `{outcome}` buyers want, and a short label for the ICP.

### 2. Build the do-not-contact list first

Do this before any scraping. Competitors engage with the same creators, and emailing them is wasted effort at best. Gather competitor domains: start from the ones the person names, then expand with a lookalike search if their stack has one. Add current customers and anything in the profile's do-not-contact field. Save it as `dnc.csv` and apply it at every later step.

### 3. Scrape engagers weekly

Read `references/list-builders.md`. The capability is LinkedIn post engager scraping. Many stacks use a scheduled Apify actor for this; some list builders have it built in.

Each run collects the people who engaged with those creators' posts over the last 7 days. Run it on the same day every week. The playbook's example is Sunday.

Set it up to repeat: a schedule in the scraping tool, or a scheduled run of this skill if the environment supports scheduling. Otherwise tell the person to run the skill weekly.

The playbook does not define which engagement counts. Default to both likes and comments. Comments are the stronger signal if volume needs cutting.

### 4. Dedupe against a master database

Keep `master-leads.csv` and dedupe on LinkedIn URL at two points: when new engagers come in, and again just before the campaign upload. The same people engage week after week, so this play creates duplicates faster than any other.

### 5. Filter, enrich, route

- Filter engagers to the ICP's titles and company types. Most of a creator's audience will not be buyers.
- Apply the do-not-contact list.
- Enrich emails and validate them.
- Route: email first, then InMail for open profiles, then a connection request.

### 6. Write the copy

Read `references/copy-rules.md`. One rule is specific to this play: **do not name the creator.** Saying "saw you liked a post by {creator}" feels like surveillance and drags the creator into your pitch. Refer to the interest, not the source.

```
Subject: Quick question

Hey {first_name} — noticed you've been engaging with a lot of {topic} content lately. Curious if you're exploring ways to {outcome} this quarter?

If helpful, happy to share what we're seeing work right now for {icp}.
```

`{topic}`, `{outcome}` and `{icp}` are written out for the campaign from the profile. They are not per-lead variables.

### 7. Draft the campaign

Read `references/sequencers.md`. Create one evergreen campaign and add each week's new leads to it. The first run creates the campaign in draft; later runs add leads to the existing one after confirming with the person.

Hand off with the preflight results, the weekly numbers (scraped, after dedupe, after ICP filter, valid emails), and the date of the next run.

## Expectations

The playbook gives no benchmarks for this play and has no video walkthrough, so the tool settings above are sensible defaults and not prescriptions. Watch reply quality over the first few weeks and trim the creator list to the ones whose engagers reply.
