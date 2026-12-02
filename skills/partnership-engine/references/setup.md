# Setup: stack, offer and sender

Every playbook skill in this set starts here. The goal is to learn three things once, save them, and never ask again: what tools the person uses, what they sell, and who the emails come from.

## 1. Look for a saved profile first

Check the working directory for `outbound-profile.md`. If it exists, read it, confirm it in one line ("Using your saved profile: Apollo for lists, Instantly for sending, offer is X. Still right?") and move on. Only ask about fields that are missing or that this play needs and the profile lacks.

If you cannot read or write files in this environment, run the interview below and keep the answers in the conversation instead.

## 2. Check what is already connected

Before asking anything, look at the tools available in this session (MCP servers, connectors, CLIs, API keys in the environment). Tool names usually contain the platform name. Note which of these you can actually operate:

- a list builder or data source
- a sequencer (email sending platform)
- an email validation tool
- optionally a LinkedIn automation tool and a dialer

This decides how you work later. If a platform is connected, you run it directly. If it is not, you prepare exact instructions and files for the person to run themselves. Say which one applies so there are no surprises.

## 3. Ask the questions

Ask in small batches, not as one long form. If the environment has a multiple-choice question tool, use it for the stack questions. Skip anything you already know from step 2 or from the conversation.

**Batch A: the stack**

1. What do you use to build lead lists? (GetLeads, Clay, Apollo, Sales Navigator, ZoomInfo, DiscoLike, Ocean.io, something else, or "I'll give you a CSV")
2. What sequencer sends your cold email? (Smartlead, Instantly, EmailBison, lemlist, Apollo sequences, Outreach, Salesloft, something else)
3. What do you use to validate emails? If nothing, say so; the list still has to be validated before anything is sent, so agree on a tool now.
4. Optional: a LinkedIn tool (HeyReach or similar) and a dialer. Only ask if this play uses those channels.

**Batch B: the offer**

5. What do you sell, in one or two sentences?
6. Who buys it? Job titles, company type, company size, geography.
7. What problem does it solve for them, in their words?
8. What proof can you state? Named clients, numbers, case studies, reviews. Only what is true and what you are allowed to say.
9. What is the ask? (a call, a demo, an audit, a free trial, a sample) Is there a lead magnet or guarantee that makes saying yes easy?
10. What makes it attractive compared with the alternatives? (price model, speed, specialization, risk reversal)
11. Anything you must not say or anyone you must not contact? (competitors, current customers, regulated claims)

**Batch C: the sender**

12. Whose name signs the emails, with what title and company name?
13. Tone: how formal? Any phrases they always or never use?

If an answer is thin, ask one follow-up. A vague offer produces vague copy, and no play fixes that. If the person has no proof at all, say so plainly and write copy that does not lean on proof.

## 4. Save the profile

Write the answers to `outbound-profile.md` in the working directory using this shape, then tell the person where it is and that every other playbook skill will reuse it.

```markdown
# Outbound profile
Last updated: YYYY-MM-DD

## Stack
- List builder: <name> (connected: yes/no)
- Sequencer: <name> (connected: yes/no)
- Email validation: <name> (connected: yes/no)
- LinkedIn tool: <name or none>
- Dialer: <name or none>

## Offer
- What we sell:
- Who buys (titles / company type / size / geo):
- Problem we solve:
- Proof we can state:
- The ask (CTA):
- Lead magnet or guarantee:
- Why us over alternatives:
- Do not say / do not contact:

## Sender
- Name, title, company:
- Tone notes:
```

## Rules that hold for every play

- Never invent proof, client names, numbers or guarantees. If the profile does not contain it, it does not go in the copy.
- Confirm before anything that spends money or credits (exports, enrichment, scrapes), and say roughly how many records are involved.
- Campaigns are created as drafts. The person launches them. See `sequencers.md`.
