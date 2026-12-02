---
name: re-engagement-campaigns
description: Run the leadgen.io Re-Engagement Campaigns playbook on any stack. Takes no-shows, closed-lost and stalled deals from the person's CRM, applies a do-not-contact list, validates every email, writes short 1:1 emails that reference the prior contact and anything that has improved, and drafts a segmented campaign in their sequencer, repeated quarterly. Use whenever someone wants to revive old leads, re-engage closed-lost deals or no-shows, win back past prospects, email a stale CRM list or old opt-ins, get quick pipeline without buying data, or asks what the easiest outbound campaign to start with is.
---

# Re-Engagement Campaigns

Source playbook: https://leadgen.io/playbooks/re-engagement-campaigns (walkthrough: https://www.youtube.com/watch?v=wVkuynwgJVI)

The list is not cold. These people know the name and had the problem, and a few months on their budget or priorities may have changed. This is the easiest campaign to start with: no data to buy, and real context to reference.

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- Access to the CRM, or exports from it.
- Whether anything has improved since these people last spoke with them: a new product, better pricing, better results, a new feature. This shapes the email more than anything else.
- Whether they want to call as well as email.

### 2. Pull the segments

Three segments, as separate exports:

| Segment | Who | `segment` value |
|---|---|---|
| No-shows | Booked a call that never happened | `no_show` |
| Closed-lost | Had the conversation, said no or not now | `closed_lost` |
| Stalled | Went quiet mid-process | `stalled` |

If the CRM is connected, pull them directly. If not, give the person the filter for each (deal stage, meeting outcome, last activity date) and ask for CSVs. Combine into one clean file with a `segment` column. Keep people who showed up and people who did not distinguishable, because the opening line differs.

Quarterly is the default cadence. On repeat runs, pull what has entered these stages since the last run, plus anyone last contacted more than a quarter ago.

### 3. Apply the do-not-contact list

Remove closed-won deals, current customers and open opportunities, matching on email and on company domain. Do this as a separate check against a customer list if one exists, not only by CRM stage. CRMs are rarely kept clean, and a "checking in" email to a paying customer is an embarrassing mistake.

### 4. Enrich only if needed

These lists usually hold a first name, last name and email. That is enough to send.

- If they want to call: reverse-look-up the LinkedIn URL from name and email, then enrich a phone number from it.
- Otherwise skip enrichment.

### 5. Validate every email

This step is non-negotiable. People change jobs, leave companies, and companies shut down. Even a list only three months old has produced bounce rates of 5 to 7 percent when sent unvalidated, which is enough to hurt a sending domain. Follow the validation step in `references/list-builders.md`: send to valid only.

### 6. Write the email

Read `references/copy-rules.md`. The framework:

1. Reference the prior interaction.
2. One sentence of context.
3. The offer: what you want them to do next.
4. The reason now, especially if something improved.
5. A low-friction ask.

The source playbook gives lines for this play but no full template or subject line, so assemble from these.

Opening line by segment:

- `closed_lost` and `stalled`: "Hey {first_name} — just reaching back out since we connected previously."
- `no_show`: "Hey {first_name} — I know you booked a call with us before, but we never got a chance to speak."

Body when something has improved:

```
Not sure if you ended up with a partner for {problem}. Since we last spoke we've {the improvement, in one specific sentence}.

Happy to reconnect and share what's changed. Open to a quick chat?
```

Body when nothing has changed. Do not invent an improvement:

```
Wanted to touch base and see if you're still in the market for {what you sell}.

If so, happy to pick it back up. Worth a quick chat?
```

For the subject, keep it short and personal, such as "Reconnecting" or "Quick question". That is a default, not something from the playbook.

Keep it 1:1, plain text and conversational. It should read like one person following up, not like a newsletter or a nurture sequence.

### 7. Draft the campaign

Read `references/sequencers.md`. Two things are specific to this play.

**Send through proper outbound infrastructure**: the sequencer, on warmed sending accounts. Not from the CRM's bulk email feature and not from the main domain without deliverability practices in place. If they have no warmed sending setup, say that it comes first.

**Segment the opener.** Use one campaign with a per-lead `opening_line` variable written into the lead file, or separate campaigns for showed and no-show. Separate campaigns are the simpler default.

Leave it in draft and hand off with the preflight results and the counts per segment.

### 8. Optional: calls

Email comes first by default. Add calls when pipeline is thin and they need answers quickly, or when deal size justifies the cost of data and labor. Calling works very well with good numbers. Give the caller the segment and the prior context for each lead.

Skip LinkedIn for this play. It is a social setting and it is harder to drive a meeting from there.

## Expectations

The playbook reports 7 to 14 percent reply rates on these campaigns, and a surge of replies and pipeline for one to two weeks after each quarterly send. One cited campaign to closed-lost and no-show contacts got a 7 percent reply rate. Present these as what the playbook's author has seen, not as a guarantee; an improved offer to mention is what moves a campaign toward the top of that range.

A strong first campaign also helps new sending infrastructure, because high reply rates early are a good signal to mailbox providers.
