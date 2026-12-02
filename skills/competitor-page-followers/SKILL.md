---
name: competitor-page-followers
description: Run the leadgen.io Competitor Page Followers playbook on any stack. Gets the followers of a competitor's or ecosystem tool's LinkedIn company page, filters them to the ICP, removes the page's own employees and the person's competitors, validates contacts, writes an "I saw you follow X" call-out for the person's offer, and drafts the campaign in their sequencer. Use whenever someone wants to target followers of a competitor, followers of a LinkedIn company page, users of a tool or platform in their ecosystem, a competitor conquest or "alternatives to X" campaign, or needs a unique list and opener without much proof.
---

# Competitor Page Followers

Source playbook: https://leadgen.io/playbooks/competitor-page-followers (walkthrough: https://www.youtube.com/watch?v=gl2SHuYqRwc)

Someone who follows a company page already knows the problem that company solves. You are not educating from scratch. Following also hands you an opener nobody else is sending. This is one of the easiest plays to roll out, and it works even for an offer without much proof behind it yet.

## Two angles

- **Ecosystem or tool.** Target followers of a tool the buyers use. A CPA targets followers of QuickBooks and Xero. A cold email agency targets followers of the sending platforms. This is the recommended default.
- **Direct competitor.** Target followers of a competitor and say what makes you different. It works, and it draws more backlash, especially from founders who know the competitor. The playbook's author no longer recommends it to most people. Offer it only if the person is comfortable with that.

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- The LinkedIn company page or pages to target, and which angle.
- For the ecosystem angle: what the person does with or around that tool, and proof of it.
- For the competitor angle: the one clear difference (pricing model, speed, specialization).

### 2. Get the followers

Read `references/list-builders.md`. The capability is LinkedIn company page follower export. Some list builders have it built in; otherwise a follower-export provider delivers a file. Provider reliability varies, so check a sample before paying for a large pull.

- **Ask for the full raw export and filter it yourself.** Pre-filtering at the provider is inflexible and returns tiny lists.
- **Exception: very large pages.** Above roughly 50,000 followers, a full pull is expensive. Give the provider a couple of broad criteria, such as title seniority and geography.
- **Sanity check the file.** Scrapes sometimes return followers of the wrong company. Check that a sample of people plausibly follow the target page. If recipients later reply that they have no idea what the email means, this is the cause.

### 3. Filter to the ICP

Filter on title, industry, company size and geography from the profile. A spreadsheet filter is often the quickest and cheapest way. If the list is hard to filter on plain columns, qualify row by row against a short ICP description.

### 4. Remove the people who cause trouble

- **Current and former employees of the followed company.** Filter out anyone whose current company or past company is the page you pulled. Emailing a competitor's staff about their own employer is how people get into trouble with this play.
- **The person's own competitors and peers.** A CPA pulling QuickBooks followers will find the list full of other CPAs. Remove them.
- The do-not-contact list from the profile.

Then run the pre-campaign steps in `references/list-builders.md`.

### 5. Route channels

1. Enrich email from the LinkedIn URL. Valid email: email campaign. Email is the easiest to scale and suits a contextual call-out.
2. No email, open profile: InMail.
3. Not open: LinkedIn connection request.

### 6. Write the copy

Read `references/copy-rules.md`. Add `followed_page` to the lead file if more than one page is in play; otherwise write the name into the copy.

Ecosystem angle. The structure is: saw you follow the tool, are you getting the most out of it, proof of expertise with it, and an offer to take a look.

```
Subject: Quick question

Hey {first_name} — saw you're following {followed_page} on LinkedIn. Curious, are you getting the most use out of it?

We've {proof of expertise with the tool}. Happy to take a look at what you're doing.
```

Competitor angle. The structure is: saw you follow them, the one difference, and an ask.

```
Subject: Quick question

Hey {first_name} — saw you're following {followed_page} on LinkedIn. Thought it made sense to reach out because we do what they do, but {the difference}.

Would you be interested in speaking?
```

Softer competitor version, from the playbook page:

```
Hey {first_name} — saw you're following {followed_page} on LinkedIn. Curious if you've looked at alternatives yet, or are you still evaluating options?
```

Say nothing false or disparaging about the other company. State the difference and stop.

### 7. Draft the campaign

Read `references/sequencers.md`. One campaign per followed page keeps results readable. Leave it in draft and hand off with the preflight results and the counts at each filter stage.

## Expectations

No reply rates are quoted. For context, this is the play leadgen.io's founder credits for the agency's first 30 clients, using a pay-per-lead call-out to the followers of a larger competitor.
