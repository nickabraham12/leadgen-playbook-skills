---
name: name-drop-method
description: Run the leadgen.io Name-Drop Method on any stack. Adds one researched line that names a relevant senior colleague of the prospect ("not sure if I should speak with you or {colleague_name}") to a cold email campaign, builds the colleague data on the person's list builder, sets up the conditional logic and A/B split in their sequencer, and drafts the campaign. Use whenever someone asks for the name-drop method, colleague name-drop, "mention a colleague" personalization, a personalization line to lift reply rates, or wants to add personalization at scale to an existing list or campaign.
---

# Name-Drop Method

Source playbook: https://leadgen.io/playbooks/name-drop-method (walkthrough: https://www.youtube.com/watch?v=MALxNnv5Hy4)

Look up a more senior, department-aligned colleague for each prospect and name them in one line of the outreach. It works because it shows you understand how the company is organized, removes the "wrong person" objection, and makes the message feel less random.

Be straight about what this is: a reply-rate enhancer on top of an offer that already works. It gives an incremental lift that compounds at volume. It does not rescue a weak offer, and the playbook is explicit that fundamentals come first.

## When it fits

- Structured B2B organizations where you can reliably tell who sits above whom.
- A campaign and offer that already get replies.

It does not fit very small or disorganized companies where colleague mapping is unreliable. Accuracy also varies by market, which is why the split test in step 6 is part of the play and not an extra.

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- The primary lead list, already built, with company domain, title, department and company size. If they do not have one, build it first with another play or their list builder.
- The target persona, so "more senior than the target" means something.
- The problem statement the email is about.

### 2. Decide who to name

Apply this logic per lead, by company size:

| Company size | Name this person |
|---|---|
| Under 50 employees | The founder or CEO. At that size they are involved in everything. |
| Over 100 employees | A department-aligned senior: for a marketing manager, the Director of Marketing, VP Marketing or CMO. Not the CEO. |
| 50 to 100 employees | The playbook does not specify. Default to the department-aligned senior if one is found, otherwise the founder or CEO, and tell the person this band is a judgment call. |

Never name the CEO of a large company. Naming Tim Cook to someone at Apple gets replies asking why on earth you would contact him about this. That mistake is what the original version of this play got wrong.

### 3. Build the colleague data layer

Read `references/list-builders.md`. The capability needed is a people search filtered by company domain, department and seniority.

For each lead, run a second people search:

- same company domain
- same department as the prospect (skip this for the under-50 rule)
- seniority above the target persona

Take the best match and write it onto the prospect's row as `colleague_first_name` and `colleague_last_name`. If the prospect is the most senior person, or nothing comes back, leave both empty. That is expected and handled in step 5.

On Clay this is a second "find people" step run off the contact list. On a database with an API or MCP, it is one filtered search per company. In guided mode, describe that search and the two output columns.

### 4. Clean and check

- Clean the colleague's name as carefully as the prospect's. Strip emoji, credentials and odd casing. A colleague name with an emoji copied from LinkedIn is an instant giveaway that the line was automated.
- Make sure the colleague is not the prospect.
- Pulse check the first 10 rows by hand before running the whole list. Would this prospect recognize this person as someone relevant to the topic? If several are off, fix the filters.

### 5. Write the copy

Read `references/copy-rules.md`. Put the name-drop in one place only: the intro or the PS. Using both looks like you are trying too hard.

Intro placement:

```
Subject: Quick question

Hey {first_name} — not sure if you're the right person or if I should be speaking with {colleague_first_name}, but wanted to reach out about {problem}.

Open to a quick chat this week?
```

PS placement (use the full name here; it makes the connection land faster):

```
PS — wasn't sure if I should reach out to you or {colleague_first_name} {colleague_last_name}.
```

Adapt the body to the person's offer from the profile. Show both placements and let them choose.

Cold call opener, if they call and their callers can deliver it naturally:

```
Hey {first_name}, I wasn't sure if I should reach out to you or {colleague_first_name} {colleague_last_name}, but do you have 30 seconds for me to tell you why I'm calling?
```

This suits skilled callers. For a team that just works through dials, leave it out.

### 6. Draft the campaign

Read `references/sequencers.md`. Two things are specific to this play.

**Empty colleague names.** Either use conditional logic so the name-drop sentence only appears when `colleague_first_name` has a value, or split into two campaigns: leads with a colleague name and leads without. Both work. Use two campaigns if you are not certain the sequencer supports conditionals.

**The split test.** Variant A has the name-drop. Variant B is the same email without it. Set the test to be judged on positive replies. This is how you find out whether the colleague logic is right: if the name-drop version gets fewer positive replies than the plain one, the logic has errors and needs tightening before more volume goes through it.

For a dialer, upload `colleague_first_name` and `colleague_last_name` as fields the caller sees when the prospect picks up.

Leave everything in draft and hand off with the preflight results.

## Expectations

No specific lift is promised. The playbook describes it as a small increase in positive reply rate that is worth having because it is cheap to run at scale. It is never 100% accurate, and the split test is what keeps it honest.
