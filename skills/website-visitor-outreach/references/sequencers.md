# Sequencers: drafting the campaign on any platform

## Two ways of working

1. **Connected.** The sequencer is available as tools in this session. Create the campaign, add the sequence and upload the leads yourself, and leave it as a draft.
2. **Campaign pack.** The sequencer is not connected. Write the files below so the person can set it up in a few minutes.

Either way the person launches. Do not start, schedule or resume a campaign, and do not attach or change sending mailboxes unless asked. Sending is hard to undo and it uses the person's domains and reputation, so the final click is theirs.

## What a drafted campaign contains

- **Name**: `<Play> | <segment or angle> | <YYYY-MM>`; for example `Hiring Signal | SDR roles | 2026-12`.
- **Sequence**: each step with day offset, subject and body, in the platform's own variable syntax.
- **Variants**: A/B versions where the play calls for a split test, with the test set to be judged on positive replies if the platform allows it.
- **Leads**: the validated lead file, with every custom column mapped to a custom field.
- **Settings to leave for the person**: sending accounts, schedule, daily limits. Mention them in the handoff.

Plain text only. No images, no HTML templates, and no link tracking unless the person asks for it.

## Variable syntax

Write copy with neutral placeholders while drafting (`{first_name}`), then convert to the platform's syntax as the last step. Custom columns must match the uploaded field names exactly.

| Platform | Variable | Fallback when empty | Spintax |
|---|---|---|---|
| Smartlead | `{{first_name}}` | `{{#if first_name}}Hey {{first_name}},{{else}}Hey there,{{/if}}` | `{Hi|Hello|Hey}` |
| Instantly | `{{firstName}}` | `{{firstName | there}}` | `{{RANDOM | Hi | Hello | Hey}}` |
| Others | Check the platform's variable menu or docs | Check | Check |

For any platform not in the table, do not guess. If it is connected, read back an existing campaign or the tool's field list to see the syntax. If it is not, tell the person which variables the copy uses and ask them to confirm how their platform writes them.

## Conditional lines

Some plays insert a sentence only when a field has a value, such as a colleague's name. Two ways to do it:

- **Conditional logic** in the sequencer, where supported: show the sentence if the field exists, skip it if not.
- **Two campaigns**: one for leads that have the field, one for leads that do not. This works on every platform and is the safe default when you are unsure about conditional support.

A blank variable in a sent email is worse than a missing sentence. Whichever way you choose, check a preview for a lead with the field and a lead without it.

## The campaign pack (when the sequencer is not connected)

Create a folder named after the campaign containing:

- `leads.csv`: validated and ready to upload. Separate files per channel or per variant if the play splits them.
- `sequence.md`: every step and variant, already in the platform's syntax, ready to paste.
- `setup.md`: short numbered steps for that platform: create campaign, paste steps, upload leads, map fields, set the A/B test, preview, launch.

## LinkedIn tools and dialers

- **LinkedIn tools** such as HeyReach: same principle. Draft the campaign with the connection note or InMail text and the lead list, leave it paused. Connection notes are short, so write a separate version rather than trimming the email.
- **Dialers**: create or name a list for this play, upload leads with their context columns visible to the caller (the signal, any name-drop, the opener), and include a one-paragraph caller brief.

## Preflight before handing off

Run through this and report the result in the handoff message:

1. Every variable in the copy exists as a column in the lead file, with the same spelling.
2. No unconverted placeholders such as `{problem}` or `[CASE STUDY]` remain anywhere.
3. A preview of three real leads reads naturally, including one with missing optional fields.
4. Every email in the upload has a valid status. Catch-all and unknown are held back.
5. The do-not-contact list was applied.
6. The campaign is in draft or paused state.
7. Every proof point in the copy traces back to the saved profile.

## The handoff message

Keep it short: where the campaign is, how many leads by channel and variant, what the split test is measuring, what the person needs to do before launching (pick mailboxes, set schedule, review copy), and when this play should be run again.
