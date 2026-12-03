# Apollo

Apollo both finds emails and sends sequences.

## Which path
1. **Connector:** tool-search "apollo". If attached, use its tools.
2. **Composio:** `COMPOSIO_SEARCH_TOOLS` "apollo contact sequence".
3. **No connector yet:** call Apollo's REST API directly (below).

## No connector yet: REST API
Source: https://docs.apollo.io/reference/apollo-api

- Base `https://api.apollo.io/api/v1`. Headers:
  `Authorization: Bearer KEY` (older keys: `X-Api-Key: KEY`),
  `Content-Type: application/json`.
- **Needs a master API key** (sequences, custom fields and email
  accounts return 403 otherwise). Tell the user in plain words: "In
  Apollo, go to Settings → Integrations → API, create a key, switch on
  'Set as master key', and paste it here." The key is used only in this
  session's shell calls, never echoed, never saved to state.
- For scheduled runs without a connector, the key must be supplied each
  run; recommend a connector (Composio or a dedicated Apollo connector)
  so the daily task runs unattended.
- Respect rate limits (https://docs.apollo.io/reference/rate-limits);
  back off on 429.

## Endpoints used
| Step | Call | Credits |
|---|---|---|
| Mailboxes | `GET /email_accounts` → `id`, `email`, `active`, `email_daily_threshold` | 0 |
| Find sequences | `POST /emailer_campaigns/search` `{"q_name":"Letterdrop Signals"}` | 0 |
| Create sequence | `POST /sequences` (below) | 0 |
| Activate | `POST /emailer_campaigns/{id}/approve` (Activate a Sequence) | 0 |
| Find email | `POST /people/match` `{"linkedin_url":"...","reveal_personal_emails":false}` → `person.email`, `person.email_status`; fallback `first_name`,`last_name`,`domain` | 1 per email found |
| Existing contact | `POST /contacts/search` `{"q_keywords":"email or name"}` → `contact_campaign_statuses`, `emailer_campaign_ids`, `email_unsubscribed` | 0 |
| Create contact | `POST /contacts` `{"first_name","last_name","email","organization_name","title","run_dedupe":true,"label_names":["Letterdrop Signals"]}` | 0 |
| Enroll | `POST /emailer_campaigns/{id}/add_contact_ids` | 0 |

Only call `people/match` for the ranked shortlist (it spends credits).
Accept `email_status` `verified` (or `likely`/`guessed` only if the user
opted in); otherwise skip with reason "no verified email".

### Create sequence (one per persona)
```json
{
  "name": "Letterdrop Signals · CFO",
  "active": false,
  "mark_finished_if_reply": true,
  "mark_paused_if_ooo": true,
  "emailer_steps": [
    {"type":"auto_email","wait_time":0,"wait_mode":"minute",
     "emailer_touches":[{"type":"new_thread","status":"approved","include_signature":true,
       "emailer_template":{"subject":"Payout Reconciliation","body_html":"<p>Hi {{first_name}},</p><p>...</p>"}}]},
    {"type":"auto_email","wait_time":3,"wait_mode":"day",
     "emailer_touches":[{"type":"reply_to_thread","status":"approved","include_signature":true,
       "emailer_template":{"subject":"","body_html":"<p>...</p>"}}]}
  ]
}
```
Merge tags: `{{first_name}}`, `{{company}}`, `{{title}}`. Personas get
their own sequence, so no subject or body fields are needed; never ask the
user to create `*_email_subject` / `*_email_body` fields. The one per-lead
field is `opening_line` (the main skill's customised first line): create it
once yourself with `POST /fields`
`{"label":"...","modality":"contact","type":"textarea"}` (master key),
or via **Browser fallback** (Settings → Objects → Contact fields).

If `POST /sequences` is unavailable to the key, create the sequence in
the browser (Sequences → Create → From scratch), paste the steps, save
it inactive, and read its id back with the search call.

### Enroll
`POST /emailer_campaigns/{id}/add_contact_ids` with query params:
- `emailer_campaign_id={id}`, `contact_ids[]=...`
- `send_email_from_email_account_id[]=` the user's sending mailbox id(s)
- `status=paused`: the user activates the sequence after reviewing it
- leave `sequence_active_in_other_campaigns`,
  `sequence_finished_in_other_campaigns`, `sequence_unverified_email`
  at `false` so Apollo skips people already being worked
Read back with contacts search and log skipped reasons.

## Review
The sequence stays inactive or contacts paused; the digest says "Open Apollo →
Sequences → Letterdrop Signals → Activate".
