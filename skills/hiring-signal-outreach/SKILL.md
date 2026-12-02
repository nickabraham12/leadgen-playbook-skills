---
name: hiring-signal-outreach
description: Run the leadgen.io Hiring Signal Outreach playbook on any stack. Finds companies that posted relevant jobs in the last 7 days, expands each to the right decision makers by company size, removes recruiters and HR, validates contacts, writes job-referenced copy for the person's offer (agency or recruiter angle), and drafts a weekly-refilled campaign in their sequencer. Use whenever someone wants to target companies that are hiring, use job posts or open roles as a buying signal, run a "saw you're hiring for X" campaign, or sell a service or candidates to companies with open roles.
---

# Hiring Signal Outreach

Source playbook: https://leadgen.io/playbooks/hiring-signal-outreach (walkthrough: https://www.youtube.com/watch?v=dceamhgR5xs)

A job post is a company saying in public that it has a problem, a budget and some urgency. Scrape new posts every week, find the person who owns that problem, and open with the role they are hiring for. Run it as an evergreen background campaign.

## When it fits

- **Agencies, service providers, consultants and tech vendors** whose offer can replace or complement the hire. A marketing agency watches for SEO director, head of marketing and paid media manager roles.
- **Recruiters**, who watch for the roles they place.

It works best when the person can sell across industries. Adding a tight industry filter on top of a specific role shrinks the weekly list to almost nothing. Some companies are set on hiring in-house and will not reply; that is normal.

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- Which angle: outsource (agency or service) or candidate (recruiter).
- 3 to 5 related job titles to monitor. A single very specific role rarely has enough openings in a week, so lean toward volume. Suggest the set from the offer and let them edit it.
- Any geography or company size limits.

### 2. Pull job posts from the last 7 days

Read `references/list-builders.md`. The capability is job post search. Common routes are a LinkedIn Jobs scraper on Apify run on a schedule, or a list builder with job data built in.

- Filter to posts created in the last 7 days and run it weekly.
- LinkedIn search results are capped (about 1,000 per search by the playbook's account), however many it says it found. If a search exceeds the cap, slice it into smaller searches by title, location or other filters and combine the results.
- Optional: qualify the companies, for example B2B only, by reading each company's site against a one-line test.

Keep per post: company name, domain, job title posted, post date, and the hiring manager's name and profile if the post shows one.

### 3. Find the decision maker

Roughly one post in five shows who posted it. Split the list:

- **Hiring manager shown:** enrich that person and reach out directly.
- **Not shown:** run a people search at the company for the senior person in the relevant department.

Choose who to look for by company size:

| Company size | Target |
|---|---|
| Under 15 employees | Founder or CEO |
| 50 to 200 employees | Director or Head of the relevant department |
| Larger | Specific senior titles in that department: VP, Director, Head of |
| 15 to 50 employees | Not specified in the playbook. Default to founder or CEO plus a head of department if one exists, and tell the person this is a judgment call. |

To build the title list, ask: which titles are senior to this role? For an SDR opening that is VP of Sales and SDR Manager. Write the titles into the search.

The page version of this play says to contact a listed hiring manager directly; the video goes further and expands to other decision makers even when one is listed, to make the list bigger. Default to expanding, capped at two or three people per company, and tell the person they can restrict to the hiring manager only.

### 4. Remove recruiters and HR

Drop anyone with Talent Acquisition, Recruiter, Recruiting or HR in the title, internal or external. They post many of the jobs and have no interest in an outside provider. Missing this step is the classic way to waste this play.

Then run the pre-campaign steps in `references/list-builders.md`. Dedupe against `master-leads.csv`, since roles stay open for weeks and the same company will reappear.

### 5. Route channels

1. Valid email: email campaign. This is the primary channel.
2. No valid email, open LinkedIn profile: InMail. It works well here because the job post is public context.
3. No open profile: connection request.
4. Otherwise stop.

Do not route to cold calls. The playbook's experience is that calling is not a meaningful driver for this play.

### 6. Write the copy

Read `references/copy-rules.md`. Add `job_title_posted` to the lead file as a per-lead variable.

Outsource angle. The structure is: the role they posted, the alternative to hiring, then the value proposition and proof.

```
Hey {first_name} — saw {company_name} just posted a {job_title_posted} position. A lot of teams in your space bring us in to handle {function} while the new hire ramps up.

Instead of waiting 3 months for the new hire to ramp, we can start {outcome} this week.

Worth a quick chat?
```

A more direct form of the same angle: "saw you're hiring for {job_title_posted}. Instead of hiring full-time, have you considered outsourcing this to a team like ours?" followed by proof from the profile. Choose based on whether the offer replaces the hire or supports it.

Candidate angle, for recruiters:

```
Hey {first_name} — saw you're hiring for {job_title_posted}. We have someone in our pipeline who matches this closely. Want me to send over their resume?
```

Only use the candidate angle if a matching candidate really exists.

Clean `job_title_posted` before using it. Raw titles such as "Sr. SDR (Remote) - EMEA" read badly in a sentence. Normalize to the plain role name.

### 7. Draft the campaign

Read `references/sequencers.md`. One evergreen campaign per angle; add each week's new leads. The first run creates it in draft, later runs add leads after confirming.

Hand off with the preflight results, the weekly numbers (posts found, companies, contacts after recruiter removal, valid emails), and the next run date.

## Expectations

No reply rates are quoted. The playbook's position is that this is not a high-volume campaign unless run at large scale, and that it converts better than cold traffic because the need is declared.
