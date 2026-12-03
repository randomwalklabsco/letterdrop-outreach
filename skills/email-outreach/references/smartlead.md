# Smartlead

Smartlead sends; it does not find emails. Pair it with an email finder
(Apollo, FullEnrich, Clay, or a CRM record) for D3.

## Which path
1. **Connector:** tool-search "smartlead". If attached, use its tools
   and native terms (campaign, lead, sequence, email account).
2. **Composio:** `COMPOSIO_SEARCH_TOOLS` "smartlead campaign add leads".
3. **No connector yet:** below.

## No connector yet
Source: https://www.smartlead.ai/blog/smartlead-mcp-setup-guide

**Preferred in desktop apps: install the Smartlead MCP** (5 minutes,
survives scheduled runs). This only works in apps that run connectors on the
user's computer (Claude Desktop, Claude Code). In web apps (ChatGPT, Gemini,
Claude on the web, Grok), use the direct API calls or the browser below
instead. Walk the user through it in plain steps, one message:
1. In Smartlead, open **Settings → Integrations → API Keys** and copy
   the key. (Needs a paid Smartlead plan.)
2. Make sure Node.js LTS is installed (nodejs.org).
3. Add this to the Claude Desktop config file
   (Mac: `~/Library/Application Support/Claude/claude_desktop_config.json`,
   Windows: `%APPDATA%\Claude\claude_desktop_config.json`), keeping any
   servers already there:
   ```json
   {
     "mcpServers": {
       "smartlead": {
         "command": "npx",
         "args": ["-y", "@smartlead/mcp-server"],
         "env": { "SMARTLEAD_API_KEY": "paste-key-here" }
       }
     }
   }
   ```
   For Claude Code: `claude mcp add smartlead -e SMARTLEAD_API_KEY=... -- npx -y @smartlead/mcp-server`
4. Restart Claude, then say "done".

If the user is linked to their computer and approves, you may add the
config block yourself (they paste the key into the file, not the chat).
Troubleshooting from the guide: tools missing → invalid JSON; key
rejected → regenerate, remove trailing spaces; "npx not found" → install
Node LTS.

The MCP exposes 116+ tools across campaigns, leads, email accounts,
deliverability, analytics and webhooks. Map the steps below onto them.

**Fallback: direct REST API** (this session only, if the user pastes a
key and wants to go now). Base `https://server.smartlead.ai/api/v1`,
auth `?api_key=KEY` on every call. On 429, back off exponentially. Run
from the shell; never print the key.

## Endpoints used (REST names; MCP tools mirror them)
| Step | Call |
|---|---|
| List mailboxes | `GET /email-accounts` (use active ones; `message_per_day` = capacity) |
| List campaigns | `GET /campaigns/` |
| Create campaign | `POST /campaigns/create` `{"name": "Letterdrop Signals · CFO"}` |
| Save sequence | `POST /campaigns/{id}/sequences` (below) |
| Attach mailboxes | `POST /campaigns/{id}/email-accounts` `{"email_account_ids":[...]}` |
| Schedule | `POST /campaigns/{id}/schedule` `{"timezone":"America/New_York","days_of_the_week":[1,2,3,4,5],"start_hour":"09:00","end_hour":"17:00","min_time_btw_emails":8,"max_new_leads_per_day":N}` |
| Settings | `PATCH /campaigns/{id}/settings` `{"stop_lead_settings":{"stop_on_reply":true},"track_settings":{"track_open":false,"track_click":false}}` |
| Start / pause | `PATCH /campaigns/{id}/status` `{"status":"ACTIVE"}` or `"PAUSED"` |
| Lead lookup | `GET /leads/by-email?email=...` (which campaigns, status) |
| Add leads | `POST /campaigns/{id}/leads` (max 400 per call, below) |
| Read back | `GET /campaigns/{id}/leads` |

Sequence body (one per persona, 5 steps, `delay_in_days` relative to the
previous step):
```json
{"sequences":[
 {"seq_number":1,"seq_delay_details":{"delay_in_days":0},"subject":"Payout Reconciliation","email_body":"Hi {{first_name}},<br><br>..."},
 {"seq_number":2,"seq_delay_details":{"delay_in_days":3},"subject":"","email_body":"..."},
 {"seq_number":3,"seq_delay_details":{"delay_in_days":4},"subject":"","email_body":"..."}
]}
```
Empty subject on later steps keeps them in the same thread. Merge tags:
`{{first_name}}`, `{{company_name}}`, plus `{{opening_line}}`, the main skill's
customised first line, sent as a custom field on each lead (Smartlead custom
fields are free-form per lead; nothing has to be created first).

Add-leads body:
```json
{"lead_list":[{"email":"a@b.com","first_name":"Ada","last_name":"Lee","company_name":"Acme","linkedin_profile":"https://linkedin.com/in/...","custom_fields":{"job_title":"CFO","letterdrop_persona":"CFO"}}],
 "settings":{"ignore_global_block_list":false,"ignore_unsubscribe_list":false,"ignore_duplicate_leads_in_other_campaign":false}}
```
Keep all three settings `false`: Smartlead then skips blocked,
unsubscribed and already-in-another-campaign leads for you. Read
`skipped_leads` in the response and log the reasons.

## Review
The campaign stays `PAUSED`; leads accumulate; the digest says "Open
Smartlead → Letterdrop Signals campaigns → Start".

## Browser fallback
Use only for things the key/MCP can't do (e.g. connecting a new
mailbox). See the main skill's **Browser fallback** rules.
