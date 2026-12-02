---
name: partnership-engine
description: Run the leadgen.io Partnership Engine playbook on any stack. Identifies adjacent providers who serve the same customers without competing, builds a lookalike list of them, finds the principals, writes a short referral-partnership email for the person's offer, drafts the campaign in their sequencer, and sets up a monthly partner nurture and referral tracker. Use whenever someone wants referral partners, channel or reseller partners, a partnership or affiliate outreach campaign, to reach CPAs, consultants or other adjacent providers who serve their ICP, or deal flow from partners instead of direct cold outreach.
---

# Partnership Engine

Source playbook: https://leadgen.io/playbooks/partnership-engine-playbook (walkthrough: https://www.youtube.com/watch?v=bsaFsN8grAM)

Do not pitch the buyer. Pitch the people who already serve the buyer from a different angle and propose a referral partnership. A loan broker partners with CPAs, tax advisors, fractional CFOs and bookkeepers, because they see the books of clients who may need capital. A cold email agency partners with a CRM vendor whose customers need leads to get value from the product.

This is a relationship campaign, not a client acquisition blast. Results are lumpy: a partner may send several deals one month and none the next. It compounds over time.

## Check the fit before building anything

Ask about these and be direct if the answer is no:

- **Is lead flow already covered?** This is not a first campaign and not instant pipeline. The playbook's bar is that someone not already setting 10 to 20 calls a week should focus elsewhere. If that is them, say so and suggest a direct play.
- Is the offer high-ticket, or hard to pitch cold?
- Is the ICP well defined?
- Is there margin for revenue share, if they want to offer it?

## Workflow

### 1. Setup

Read `references/setup.md` and complete it (or load the saved profile). This play also needs:

- The adjacent partner types. Ask: who else sells to your customers and does not compete with you? Suggest candidates from the offer and let them choose two or three.
- One strong example company for each partner type, to seed the lookalike search.
- The deal structure, decided before any email goes out: two-way referrals, revenue share, or reselling. Revenue share often reduces friction. Do not suggest percentages; that is their commercial decision.
- A one-line value proposition, so a partner can tell they are legitimate.

### 2. Build the partner list

Read `references/list-builders.md`. The capabilities are lookalike company search and people search.

1. Seed the lookalike tool with the example adjacent provider and export the similar companies. Check a sample and tighten with homepage keywords if it is noisy.
2. At each company find the principals: Founder, Partner, Owner, Managing Director.
3. Enrich emails. Phone numbers are optional.
4. Run the pre-campaign steps. Remove anyone who is already a partner or a customer.

Keep each partner type in its own segment so the copy can name the right angle.

### 3. Write the copy

Read `references/copy-rules.md`. Keep it simple, conversational and low pressure. Collaboration is not threatening, so replies come more easily than with a sales pitch.

```
Subject: Quick idea

Hey {first_name} — saw you work with {icp} from the {adjacent_angle} side.

We serve the same market from a different angle: {your_value_prop}.

Curious if there's an opportunity to set up a simple referral partnership here.

Open to a quick call next week?
```

`{icp}`, `{adjacent_angle}` and `{your_value_prop}` are written out per segment from the profile. For CPAs serving small manufacturers, `{adjacent_angle}` is "accounting". Leave the deal terms out of the first email; they belong on the call.

### 4. Draft the campaign

Read `references/sequencers.md`. Email only. The playbook recommends no other channel for this play. One campaign per partner type. Leave it in draft and hand off with the preflight results.

### 5. Build the back end

This is the part people skip, and it is why the play fails for them: twenty emails go out, three calls happen, and nothing follows. Set this up before launch.

Create `partner-tracker.csv`, or the same fields in their CRM if it is connected:

`partner_name, company, partner_type, email, status, deal_structure, agreed_date, last_check_in, next_check_in, referrals_sent, referrals_closed, lead_quality_notes`

Then set the routine:

- **Every 30 days, check in with every agreed partner.** Send something of value (a recent win, a case study, a new offer) and ask whether they have anyone to send over. Draft these check-ins for the person each month from what is new in their profile.
- **Track** who refers, how often, the quality of the leads and how the conversations go.
- **Reward the top partners.** How is their call.

If the environment supports scheduled tasks, offer a monthly reminder. Otherwise tell them to run this skill monthly and say "partner check-in".

## Expectations

Reply rates run higher than direct cold outreach, though the playbook gives no number. Do not judge this play on its first month.
