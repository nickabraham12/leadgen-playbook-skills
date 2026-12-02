---
name: local-business-outreach
description: Run the leadgen.io Local Business Outreach playbook on any stack. Builds a city-based list of local business owners, including businesses that only have public or Gmail-style emails, writes "I'm nearby" call openers and casual emails for the person's offer, and drafts the campaign in their sequencer and dialer, on a monthly refresh. Use whenever someone sells to local businesses (HVAC, janitorial, dental, contractors, agencies serving a city), wants to prospect in their own city or neighborhood, asks for local lead gen, Google Maps style lists, or a coffee-meeting style outreach campaign.
---

# Local Business Outreach

Source playbook: https://leadgen.io/playbooks/local-business-outreach (walkthrough: https://www.youtube.com/watch?v=ARka4w90yOA)

For a local ICP, being nearby is the easiest opener in outbound. It reads as networking instead of a pitch, and it lets the sender offer things a remote competitor cannot: coffee, lunch, stopping by.

## When it fits

The person sells to local businesses and is based in the same city: janitorial, agencies, SEO, HVAC and similar. It does not fit enterprise software, narrow niche markets or account-based selling.

The proximity has to be real. If the sender is not actually in or near the city, this play does not apply; do not fake it.

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- The sender's city, and neighborhood if the city is large ("nearby in Uptown" is stronger than the city alone).
- The business types to target, or "any local business".
- Whether they will make calls, and whether they would really meet in person. Many people prefer not to; that is fine, and the copy should only offer what they will do.

### 2. Build the city list

Read `references/list-builders.md`. Filter by city, by business type if they have one, and by owner-level titles: Owner, Founder, President, Managing Partner and the variants that fit the trade. If they sell to any local business, skip the industry filter.

Choose the sourcing method with the person. Start with the first; add the others for coverage once the campaign is proven.

1. **Standard B2B database.** Set the city on both the company location and the person's location. Quickest to launch, usually today. Misses many traditional businesses.
2. **Public email sources.** Many local businesses, especially outside the largest cities, have no professional email. They use a Gmail-style address or an info@ inbox, which standard databases do not carry. Tools that surface the emails published on a company's website (DiscoLike does this; Google Maps scrapers often do too) fill that gap. Expect two or three emails per business; split them into one row each. There will usually be no first name.
3. **Website scan.** Start from a large list of local businesses and extract the public contact email from each website, with a table tool such as Clay or by reading the sites directly.

Enrich phone numbers if they will call. Then run the pre-campaign steps in `references/list-builders.md`.

### 3. Route channels

- Phone number found and they call: dialer list. Calls come first in this play.
- Otherwise email.
- Skip LinkedIn. Local business owners rarely have open profiles, and lists built by methods 2 and 3 often have no LinkedIn profile to match.

### 4. Write the copy

Read `references/copy-rules.md`. Keep the tone casual and neighborly.

Email, when there is a first name:

```
Hey {first_name} — saw you're based in {city}. I'm nearby in {sender_area}.

We {what you do} for local {business_type} businesses and thought it made sense to connect.

Would you rather grab a coffee, or want me to stop by?
```

If they do not meet in person, end with "Open to a quick call this week?" instead.

Email to a public address with no first name. Do not pretend to know who is reading:

```
Hey — not sure if this is the best email, but it's the only one I could find.

I'm based nearby in {sender_area}. We {what you do} for local {business_type} businesses in {city} and thought it made sense to connect.

Who's the right person to speak with?
```

Call opener:

```
Hey {first_name}, I saw you're based in {city}. I'm actually nearby in {sender_area}. Do you have 10 seconds?
```

Then a short script for the caller, built from the profile and following this shape:

1. Who you are, and a true observation about their business.
2. What you do for businesses like theirs, with one proof point if the profile has one. Do not invent a result.
3. How it works in one sentence.
4. The ask: "Would it make sense to chat for 10 minutes this week?"

Stay flexible on the follow-up. If they agreed to coffee and schedules do not line up, offer a quick call. The meeting matters, not the format.

### 5. Draft the campaign

Read `references/sequencers.md`. Keep leads with a first name and leads without in separate campaigns or variants, since the opener differs. For the dialer, upload the list with city and business type visible and include the caller script.

Leave everything in draft and hand off with the preflight results.

### 6. Repeat monthly

Each month pull a fresh list for the city, dedupe against `master-leads.csv`, refresh the copy a little, rotate the angle, and run it again. The value compounds as the sender becomes a known local name.

## Expectations

No reply or connect rates are quoted. The playbook's guidance is simply that anyone whose ICP is local business in any form should be running this.
