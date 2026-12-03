# Other sending tools

For any sequencer without its own reference file (Instantly, lemlist,
Outreach, Salesloft, Reply, Mailshake and similar), use the same steps as the
main skill. Only the tool's own names change.

## Which path
1. **Connector:** tool-search the tool's name. If attached, use its tools
   and its own terms (campaign, sequence, cadence, prospect, lead, mailbox).
2. **Connector platform:** search a connector platform such as Composio for
   "<tool> add lead to campaign".
3. **Neither:** suggest the tool's connector if the directory has one, and
   carry on with setup: personas, templates and state don't depend on it.
   Create sequences and add leads with **Browser fallback** until a
   connector is added. Don't call a tool's REST API from memory: use only
   endpoints you have read in that tool's current docs in this session.

## Map each step onto the tool
| Main-skill step | What to find in the tool |
|---|---|
| List mailboxes and their daily limits | Sending accounts / mailboxes / email accounts |
| Create one sequence per persona, paused | Campaign / sequence / cadence, created inactive or paused |
| Steps: first touch, then 4 follow-ups in the same thread | Steps with a delay in days, later steps as replies with an empty subject |
| Stop on reply, business-hours schedule | Campaign settings |
| Find-or-create the person | Lead / prospect / contact by email |
| Skip unsubscribed, bounced, blocked, already in a sequence | The tool's suppression and "already in campaign" checks; keep them on |
| Add to the persona's sequence | Add lead to campaign / enroll prospect |
| Read it back | List the campaign's leads, or the person's sequence status |

Merge tags: use the tool's own first-name, company and title tags. The one
per-lead field is `opening_line` (the main skill's customised first line);
create it yourself as a custom lead field or variable. Never add custom
fields for whole subjects or bodies; one sequence per persona makes them
unnecessary.

Most of these tools only send, so pair them with an email finder for the
main skill's D3 (Letterdrop's own `contact_work_email` first, then Apollo,
FullEnrich, Clay, or the CRM record).

## Review
Sequences stay paused and leads wait in them; the digest says where to press
start.
