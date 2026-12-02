---
name: website-visitor-outreach
description: Run the leadgen.io Website Visitor Outreach playbook on any stack. Sets up or uses a website visitor identification script, filters identified visitors hard against the ICP, routes them to phone, email or LinkedIn, writes transparent and silent copy variants for the person's offer, and drafts an always-on campaign in their sequencer. Use whenever someone mentions website visitor identification, RB2B or a visitor pixel, de-anonymizing site traffic, "who is visiting my site", or wants to reach out to people who visited their website or pricing page.
---

# Website Visitor Outreach

Source playbook: https://leadgen.io/playbooks/website-visitor-outreach (walkthrough: https://www.youtube.com/watch?v=YuuktaYcW3Q)

A script on the website matches visitors' IP addresses against third-party data and returns a name, company and LinkedIn profile for the ones it can identify. A visit is a high-intent signal. You filter those people against the ICP and reach out while the visit is fresh.

Set expectations up front: this is a signal layer that runs in the background, not a primary lead source. It will not produce a thousand leads overnight, least of all on a site with little traffic, and it does not replace outbound.

## The risk to design around

IP matching is sometimes wrong. People who share a connection get mixed up: the founder browses the site from home and the tool returns their spouse, who is a doctor. Contacting that person about B2B software is how this channel gets burned. So nothing goes out until the ICP filter in step 3 has passed.

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- A visitor identification tool installed in the site header. If they have none, they need one; these tools are broadly similar, so price is a reasonable way to choose. Installation is a script tag in the site header. They, or whoever manages the site, add it. Then traffic has to accumulate.
- A clear ICP: titles, company type, size.
- Which channels they can act on: dialer, email sequencer, LinkedIn tool.

If the tool was only just installed, stop here, tell them to come back when visitors have accumulated, and prepare the rest so it is ready.

### 2. Pull visitors and enrich

Read `references/list-builders.md`. Pull the identified visitors from the tool (connected, export, or a webhook into a table). They usually arrive with first name, last name, sometimes a title, company name and a LinkedIn URL.

Enrich from the LinkedIn URL: current title, company size, industry. Keep the page visited and the visit date if the tool provides them.

### 3. Filter hard for ICP

For each visitor, answer two questions against the profile's ICP: does this person's role match, and does their company match? Only a yes on both moves forward. Drop the rest without second-guessing.

This is the step that prevents embarrassment. Be strict. A smaller list of real matches is the point.

### 4. Route by first available channel

1. **Phone found: call, and call soon.** Speed is the advantage here. The playbook's own example is a vendor who called within about half an hour of a visit and booked a demo from it. Push to one dedicated dialer list named for website visitors, with a note for the caller on where the lead came from and what to say.
2. **Else valid email:** the email campaign.
3. **Else LinkedIn:** an InMail if the profile is open, otherwise a connection request. With a well-optimized sender profile a blank connection request is fine.

Validate emails before they go to the sequencer, as always.

### 5. Write two versions

Read `references/copy-rules.md`. People disagree on whether to mention the visit, so test it.

Variant A, transparent:

```
Subject: Quick question

Hey {first_name} — saw you were checking out our site and figured I'd reach out. Are you looking into {problem} right now or was it just quick research?
```

Variant B, silent. No mention of the visit. A short direct pitch built from the profile: what you do, for whom, and a soft ask. For example: "Hey {first_name} — we {what you do} for {who}. Would love to see if you're interested."

Call opener for the transparent version:

```
Hey {first_name}, I saw you were checking out our site. Happy to answer any questions. What were you looking for?
```

### 6. Draft the campaign

Read `references/sequencers.md`. Create one evergreen campaign with A and B as a split test judged on positive replies. Give it about two weeks before reading the result, then let the winner take the rest.

Because this play is always-on, the handoff should say how new visitors get in: a scheduled run of this skill, or an automation from the visitor tool to the sequencer. Each run dedupes against `master-leads.csv` so nobody is contacted twice.

Leave it in draft and hand off with the preflight results.

## Alternative for account-based teams

A larger company with a fixed list of target accounts may not want outreach at all. A visit can instead update the CRM, raise the account's score, or prompt the account owner to follow up. If that describes the person, offer it.

## Expectations

No reply rates are quoted for this play. Treat it as a steady trickle of high-intent conversations that costs little to keep running.
