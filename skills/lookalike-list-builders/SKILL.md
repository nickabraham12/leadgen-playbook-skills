---
name: lookalike-list-builders
description: Run the leadgen.io Lookalike List Builders playbook on any stack. Seeds a lookalike tool with the website of a best-fit customer, tightens the results with homepage keyword rules, finds and validates contacts, writes niche and general copy for the person's offer, and drafts a split-tested campaign in their sequencer. Use whenever someone wants "more companies like X", lookalikes of their best customer, a list from a seed domain, a tighter list than industry filters give, or a campaign aimed at a very specific niche.
---

# Lookalike List Builders

Source playbook: https://leadgen.io/playbooks/lookalike-list-builders (walkthrough: https://www.youtube.com/watch?v=QLWiSu5WZdY)

Most outbound underperforms because the list is wrong. Industry filters in standard databases are coarse, largely because the underlying industry labels are self-selected from a short menu. A lookalike tool reads a seed company's website and finds companies that look like it. A more specific list is what makes truly specific copy possible.

## When it fits

- A specific ICP that industry filters cannot isolate.
- Finding more customers like the best one, ideally the segment with the highest lifetime value.
- A niche solution to a big pain in one industry.

Know the limit: these tools are not fully accurate, and in some niches the noise is real. A very specific call-out sent to a wrong match gets a "that's not what we do" reply. The split test in step 6 exists to handle exactly this.

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- A seed company website: their best customer, or a perfect example of the niche. Ask which customer segment has the highest lifetime value and seed from there. More than one seed is fine; run them separately.
- Words that should appear on a matching company's homepage, and words that should not.
- A lookalike tool. If they do not have one, DiscoLike and Ocean.io are the two the playbook rates as accurate.

### 2. Generate the lookalikes

Read `references/list-builders.md`. The capability is lookalike company search from a seed domain.

Run the seed and look at the first 25 to 50 results before exporting. Expect some noise. A lead gen agency as the seed will return similar agencies and also some software tools that share its vocabulary.

### 3. Tighten with keywords

Use the tool's homepage text rules:

- **Require** words that only real matches use.
- **Exclude** words that mark the wrong kind of company. To keep software companies out of a list of agencies, exclude "free trial" and "sign up": software sites nearly always have them and agency sites rarely do.

Work out the rules by looking at what the noise has in common. Re-run and re-check a sample. Repeat until a sample of 20 is mostly right, then export. If the tool cannot filter on homepage text, qualify row by row instead: read each homepage and keep or drop it against a one-line ICP test.

### 4. Find people and validate

For each company, find the buyer titles from the profile. Enrich email, and phone if they call. Then run the full pre-campaign steps in `references/list-builders.md`: dedupe, do-not-contact, name cleaning, validation, spot check.

### 5. Route channels

In this order, using only the channels they have tools for:

1. Valid email: email campaign.
2. No valid email, open LinkedIn profile: InMail.
3. No open profile, phone number found: cold call.
4. None of those: LinkedIn connection request.

### 6. Write two versions of the copy

Read `references/copy-rules.md`. Write two variants that differ only in how specific the call-out is.

Variant A, hyper-niche. Name exactly what they are and what they sell, then tie it to the offer:

```
Subject: Quick question about {niche}

Hey {first_name} — noticed {company_name} looks similar to a lot of {niche} teams we work with. Curious if you're dealing with {specific_problem} yet?

Open to a quick 10-min chat?
```

The sharper form of A states the observation outright: "noticed you're a {niche} that sells {thing}", followed by the problem the offer solves for that kind of company. If the seed was a named customer and the profile allows naming them, "we helped {customer} achieve {result}, wondering if the same applies to you" is the strongest version.

Variant B, slightly general. Same structure, but the call-out is broad enough to stay true if the match is imperfect, such as "teams like yours" in place of the exact niche label.

`{niche}` and `{specific_problem}` are written out per campaign, not per lead. Fill them from the profile and the seed.

### 7. Draft the campaign

Read `references/sequencers.md`. Set A and B up as a split test judged on positive replies and let the sequencer send the winner to the rest of the list.

How to read the result: if the niche version wins, the list is accurate and the copy can get even more specific. If the general version wins, the list has errors. Go back to step 3 and tighten before pulling more.

Leave it in draft and hand off with the preflight results.

## Expectations

The playbook quotes no reply rates for this play. The promise is a better list and therefore more specific copy, with the split test deciding how specific to go.
