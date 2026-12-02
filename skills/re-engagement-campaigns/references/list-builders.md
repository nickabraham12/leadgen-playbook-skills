# List builders: how to pull leads on any stack

The playbooks describe what data a play needs. This file describes how to get it on whatever the person uses. Think in capabilities first, tools second.

## Three ways of working

1. **Connected.** The list builder is available as tools in this session. Run the searches yourself, show counts and a sample of 10 before exporting, and confirm before spending credits.
2. **Guided.** The platform is not connected. Give the person the exact filters, values and steps to run in their tool, and ask them to export a CSV and hand it to you.
3. **CSV in.** The person already has a list. Check its columns against the lead file below, tell them what is missing, and carry on.

Never claim a tool can do something because its name suggests it. For a connected tool, read its tool list. For an unconnected tool, check its current documentation if you can search the web, or tell the person which capability to look for.

## Capabilities the plays use

| Capability | What it means | Tools people commonly use for it |
|---|---|---|
| Company search | Filter companies by industry, size, location, keywords | GetLeads, Apollo, ZoomInfo, Clay, Sales Navigator |
| People search | Find contacts at a company by title, department, seniority | GetLeads, Apollo, ZoomInfo, Clay, Sales Navigator |
| Lookalike companies | Give a seed website, get similar companies; require or exclude homepage keywords | DiscoLike, Ocean.io, GetLeads |
| LinkedIn page followers | Export the people who follow a company page | A follower-export provider, GetLeads |
| LinkedIn post engagers | Export people who liked or commented on given posts or creators | Apify actors, GetLeads |
| Job post search | Find companies with open roles matching keywords, posted recently | Apify LinkedIn job scrapers, GetLeads |
| Local business search | Businesses by category and city, with public emails and phones | Google Maps scrapers, DiscoLike, Apollo, GetLeads |
| Website visitor ID | A script on the site that identifies visitors | RB2B and similar, GetLeads pixel |
| Email finding | Work email from name plus domain or LinkedIn URL | Any enrichment tool or waterfall |
| Phone finding | Mobile or direct dial | Any enrichment tool or waterfall |
| Reverse lookup | LinkedIn URL from name plus email | Clay and similar |
| Email validation | Mark each email valid, invalid or catch-all | Any dedicated validator |
| AI qualification | Read a website or profile and answer "does this match the ICP?" | Clay agents, or do it yourself row by row |

If the person's stack lacks a capability a play needs, say so early and offer the options: add a tool for that step, use a manual workaround, or pick a different play.

## Platform notes

Treat these as starting points. Interfaces and tool names change, so verify against the live tool list or the platform's docs.

- **GetLeads.** Has an MCP server, so it can usually be run in connected mode. Covers company and contact search, decision-maker lookup, LinkedIn company followers, job posts, local places, post engagers, a website visitor pixel and email verification. When it is connected, list its tools and map them to the capabilities above.
- **Clay.** A table-based orchestration layer rather than a single database. Typical pattern: import a list, add a "find people" step filtered by title or seniority, add enrichment waterfalls for email and phone, add an AI column for qualification. Usually guided mode: describe the table and columns to build.
- **Apollo, ZoomInfo and similar databases.** Good for standard title, industry, size and location filters. Industry labels are coarse, so tighten with keywords where you can. Set location on both the company and the person when a play is city-based.
- **Sales Navigator.** Good filters, no emails. Exports need a third-party tool, and every row then needs email finding.
- **DiscoLike, Ocean.io.** Lookalike search from a seed domain. Use homepage keyword requirements and exclusions to cut noise. DiscoLike also surfaces public emails found on company websites, which is useful for local businesses.
- **Apify.** Marketplace of scrapers. For job posts and post engagers, pick an actor by reviews, price and recent maintenance, and put it on a schedule for the recurring plays.
- **Anything else.** Ask what filters it has, map them to the capabilities above, and work in guided mode.

## The lead file

Whatever the source, normalize to one CSV per campaign with these columns. Leave a column empty rather than guessing.

`first_name, last_name, title, company_name, company_domain, email, email_status, linkedin_url, phone, city, country, source, signal`

Add play-specific columns as the play requires, for example `colleague_name`, `job_title_posted`, `followed_page`, `segment`. `signal` holds the reason this person is on the list, in plain words.

## Before a list goes anywhere near a campaign

1. **Dedupe** on email, then on LinkedIn URL. For recurring plays, also dedupe against everything sent in earlier runs. Keep a master file (`master-leads.csv`) and append to it.
2. **Remove the do-not-contact list**: current customers, open deals, competitors, and anything the profile says not to touch. Match on domain as well as email.
3. **Clean names.** Strip emoji, titles, credentials and all-caps from first names and company names. "ACME, INC." becomes "Acme". This applies to every name that appears in copy, not only the recipient's.
4. **Validate every email.** Keep valid. Drop invalid. Hold catch-all in a separate file and let the person decide. This is never optional, because bounces damage the sending domains.
5. **Spot check 10 rows** against the play's intent. If three or more are wrong, fix the filters before going further.
6. **Report**: rows found, rows after dedupe, rows after DNC, rows valid, and how they split by channel.

## Channel routing

Most plays route each lead to the first channel that is available. The default order, unless the play says otherwise:

1. Valid email: cold email campaign.
2. No valid email, LinkedIn profile is open: InMail.
3. No open profile: LinkedIn connection request.
4. Phone number available and the play uses calls: dialer list.

Only route to channels the person actually has a tool for. If they only send email, say how many leads fall out and move on.
