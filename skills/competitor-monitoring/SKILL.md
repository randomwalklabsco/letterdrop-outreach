---
name: competitor-monitoring
description: Read Letterdrop competitor-signal data correctly, through the Letterdrop connector (or, optionally, the Letterdrop API). Covers connecting, which accounts are in a competitor's sales cycle, who is on the buying committee, and what the CRM says. Load this before reading any Letterdrop data, because several fields do not mean what their names suggest. Use for competitor signals, in-market accounts, buying committees, attribution, "which accounts are in market and who should we reach out to", or when building an outreach list, CSV or pipeline report from Letterdrop data.
---

# Reading Letterdrop competitor-signal data

Letterdrop finds companies that look like they are buying from a competitor
right now, and the people involved. The data answers two different questions,
*what happened* and *what we are willing to claim about why*. Most mistakes
come from reading the first as if it answered the second.

## Getting the data

**The Letterdrop connector is the default.** It works in any AI assistant
that accepts a custom connector (Claude, ChatGPT and others)
and needs only a sign-in, no key. Its address is
`https://mcp-extended.letterdrop.com/mcp`.

If no Letterdrop tools are available, tell the user only this, then stop:
"First, connect Letterdrop to this app. Add a connector (some apps call it an
app, a plugin or a custom connector) named Letterdrop with this link:
https://mcp-extended.letterdrop.com/mcp, then sign in to Letterdrop."

### Reading with the connector
- For outreach, only read through it. The connector also has tools that send
  messages and change workflows; outreach never uses them, because the user
  sends every message themselves.
- `list_workspaces` says which workspace the connection reads. Say which
  workspace an answer is from when there are several.
- **Who to contact today:** `prioritize_accounts` (`goal: "outreach"`, the
  default; `limit` up to 50, `people_per_account` up to 3). It returns
  accounts best first in Letterdrop's order (High, Medium, then Low
  priority), each with `why_now` and its `people` (`contact_name`,
  `contact_job_title`, `contact_linkedin_url`, `contact_type`, `contact_fit`,
  `what_they_did`, `recommended_channels`, and `has_email: true` when
  Letterdrop already found a work email). It already leaves out customers,
  accounts with an open deal or recent outreach, recent losses, and accounts
  someone dismissed or claimed, and counts them in `excluded_counts`.
- It reads only accounts with a dated signal. Accounts whose signals are all
  historic are still worth contacting: also call `find_accounts` with
  `preset: "sell_now"`, `sort: "account_priority"`, `filter:
  {"account_signal_is_historic": true}` and `include: ["contacts",
  "buying_committee", "contact_info"]`, following
  `pagination.next_cursor`, and skip rows whose `work_status` is
  `dismissed`, `claimed` or `in_outreach`.
- Keep Letterdrop's order. Priority already weighs the signals, the people
  involved, recency, the cycle stage and the CRM history: don't re-rank by
  any of those, and don't drop or move down an account for lacking a recent
  date. Contact Strong fit people first. When a person's
  `recommended_channels` is set (for example "LinkedIn + Call"), use only
  the channels it names; a blank means no plan, not "don't contact".
- `get_account_brief` is one company in depth: why now, a dated timeline,
  the people with their work emails (`contact_work_email`), what the team
  already did there, and deals.
- These tools use the same field names as the Letterdrop API, so the names
  in the outreach skills apply as written. Only if they're missing, fall
  back to `get_competitor_monitoring_table` (deprecated) with `preset:
  "sell_now"`, `sort_field: "priority"` and `include: ["contacts",
  "buying_committee"]`; its field names differ (see
  `references/api-and-connector-fields.md`).
- `get_knowledge_base_buyer_filters` is who counts as a buyer.
- `get_knowledge_base_company_context` is what the user's own company does
  and who it sells to, as their team wrote it in Letterdrop.
- `get_outbound_messaging_insights` (API: `get /outbound-messaging-insights`)
  is what the team's own outbound messages that booked meetings have in
  common: patterns for the opener, the problem, what makes the product
  different, social proof and the call to action, with example messages.
  The outreach skills write from it when its `status` is `ready`.
- Contacts carry `profileUrl` (LinkedIn), `jobTitle`, `workEmail` when
  Letterdrop already found one, `contacted`, `contactRole` and
  `buyingCommitteeRole`. Companies carry `isExistingCustomer`,
  `latestOpportunityIsClosed` (`false` means an open deal) and `dealStatus`
  (the latest deal's stage name).

### Optional: the Letterdrop API
When the assistant can run scripts on the user's computer (for example Claude
Code) and the user prefers an API key, the bundled script reads the same data
through the read-only Letterdrop API (https://docs.letterdrop.com). Use it
only if the connector isn't available or the user asks for it. Never ask for
a key when the connector works.

```
python3 "${CLAUDE_PLUGIN_ROOT}/skills/competitor-monitoring/scripts/letterdrop_api.py" <command>
```

If `${CLAUDE_PLUGIN_ROOT}` was not filled in, the script is in this skill's
own folder at `scripts/letterdrop_api.py`. It needs only Python 3.

#### API step 1: check the key
Run `letterdrop_api.py check` once per session, before the first read.

| Result | What to do |
|---|---|
| `OK: ...` (exit 0) | Use the API for reads. The line names the competitors the workspace tracks: use them to say which workspace this is ("Working from your Letterdrop workspace that tracks Rival BI and Contoso Cloud"). |
| `NO_KEY` (exit 2) | Use the connector. Ask for a key (**API step 2**) only if there is no connector. |
| key rejected (exit 3) | The key was revoked or mistyped. Ask for a new one: **API step 2**, starting with "The Letterdrop key I have stopped working." |
| can't reach the API (exit 4), or this session has no shell | Use the connector, silently. |

#### API step 2: ask for a key (one message)
This is the one technical thing the user is ever asked to do. Send exactly
this shape:

> To read your Letterdrop leads I need an API key from Letterdrop. It takes a minute:
> 1. Open Letterdrop at https://app.letterdrop.com and go to **Settings → Integrations → Manage API keys**.
> 2. Click **Create key**, name it "Claude outreach", and copy it.
> 3. Paste it here.

Recommend a new key rather than the `default` one, so it can be revoked on
its own later. If you already know the workspace id (from the connector's
`list_workspaces`), you may link straight to
`https://app.letterdrop.com/<workspace id>/settings/integrations`.

When the user pastes it, save it right away and never repeat it:

```
python3 ".../letterdrop_api.py" save-key <<'EOF'
<the key the user pasted>
EOF
```

`save-key` checks the key with Letterdrop before saving it to
`~/.config/letterdrop/api_key` (readable only by the user). Then confirm in
one line: "Connected to your Letterdrop workspace (it tracks Rival BI and
Contoso Cloud)."

Never write the key anywhere else: not in a state doc, settings note, file in
the user's folders, scheduled-task prompt, message or summary. If the user
asks to disconnect, run `letterdrop_api.py forget-key` and tell them to
delete the key in Letterdrop too.

**Where the key lasts.** The key file lives on the machine running the
session. On the user's own computer (Claude desktop app, Claude Code) it
stays, so scheduled runs find it. In a cloud session it lasts only for that
session: a later scheduled run there finds no key, uses the connector if it is
connected, and otherwise asks for the key again. In Claude Code, the plugin
can also hold the key for you (set it with `/plugin`, under this plugin's
options); it then arrives as `LETTERDROP_API_KEY` and `check` uses it.

One key reads one workspace. To read a different workspace, use that
workspace's key (or switch workspaces in the connector).

#### API step 3: read
`letterdrop_api.py get PATH name=value ... [--all] [--max-rows N] [--out FILE]`

- Write anything bigger than a page to a file with `--out` and process it
  with a short script; don't paste raw JSON into the chat. List endpoints
  wrap their rows: `data.accounts` (`/accounts`), `data.contacts`
  (`/contacts`), `data.target_accounts`; single objects come back as
  `data.account`, `data.buying_committee`, `data.opportunities` and so on.
- The first page of a new filter combination can take up to a minute (it
  computes the table); later pages and repeats are cached and fast. Don't
  retry while it runs.
- Repeat a parameter for a list (`account_priority=High
  account_priority=Medium`); never comma-join. `include` is the one
  comma-joined parameter (`include=contacts,buying_committee`).
- `--all` follows `pagination.next_cursor` until done; cap it with
  `--max-rows`. Use `page_size=100` on `/accounts`.
- Filters run on the server across every page. Narrow with them rather than
  fetching everything and dropping rows. `GET /fields object=account` lists
  every key, whether it can be filtered, and the values it takes (competitor
  names, CRM stages, owners).
- Rate limits are per workspace (10 requests a second, 20 uncached
  computations a minute). The script waits out a 429 on its own. Data
  refreshes daily, so one pull per run is enough.

| Need | Call |
|---|---|
| The lead table (one row per company, people nested) | `get /accounts ...` |
| One row per person instead | `get /contacts ...` (same filters, `page_size` up to 500) |
| One company you already know | `get /accounts/lookup domain=acme.com` |
| Its decision-makers without signals | `get /accounts/{account_id}/buying-committee` |
| What the team already did there (from the CRM) | `get /accounts/{account_id}/outreach include=contact_info` |
| Its CRM deals | `get /accounts/{account_id}/opportunities` |
| Its job postings (dated, sourced facts) | `get /accounts/{account_id}/job-postings` |
| Who counts as a buyer | `get /buyer-filters` |
| Vendors in your category (competitors tracked) | `get /vendors` (`get /tracked-competitors` if that is a 404) |

URL-encode `account_id` in a path (`domain:acme.com` → `domain%3Aacme.com`).
Work emails and phones that Letterdrop already found come only with
`include=contact_info`.

The API only reads. Its one write, `POST /target-accounts`, needs the user's
go-ahead.

Field names differ between the API and the connector. The mapping for every
field the outreach skills use is in `references/api-and-connector-fields.md`.

## Rules that decide whether your answer is true

API names first, connector names in brackets.

**1. Historic records are not current activity.** A contact with
`signal_is_historic: true` (`isHistoricInitialConnection: true`), or an
account with `account_signal_is_historic: true`
(`hasOnlyHistoricInitialConnections: true`), is an older record whose date
is unknown, so its dates are empty on purpose. `signal_collected_date` (`collectedDate`) is
when Letterdrop recorded it, often recent. Never present it as an activity
date or describe the signal as recent. Historic-only accounts keep their
priority: keep them on outreach lists and don't move them down for lacking a
date.

**2. Buying committee members produced no signal.** `contact_type: "Signal
Contact"` (`contactType: "Engaged Contact"`) means the signal came from that
person. `contact_type: "Buying Committee"` means the opposite: they were
found as a decision-maker at an account whose signals came from *other*
people, and their `signals` list is empty. The connector also puts
`competitors` and `engagedWith` on committee entries; those describe the
account. Never say or imply that a committee member did anything themselves.

**3. The cycle stage is an estimate.** `account_vendor_cycle_stage`
(`stage`) is an estimate. Never state it as a fact. `Historical`
is not an in-market stage.

## Blanks

A blank field usually means something specific. Inventing a value for it is
worse than saying it's blank:

- Empty `recommended_channels` (`recommendedAction`): the weekly plan gave
  that person no action, or no plan exists. Not "unreachable" or
  "unqualified".
- Empty `contact_work_email` (`workEmail`): not enriched yet, not "has no
  email".
- `job_postings_status: "not_fetched"`: postings were never looked up for
  this account. Not "the company isn't hiring".
- Empty `buying_committee` (`buyingCommittee`): none was returned, either
  because `include` didn't ask for it or because discovery hasn't run. Never
  "this company has no decision-makers".
- `crm_has_open_opp: null`: the latest deal is closed but an older one might
  be open. Check `/opportunities` before calling the account deal-free.
- `existingAccount: null` (connector): the CRM lookup was unavailable. Not the
  same as net-new.

## What this skill does not do

This skill only reads. Reaching out is the `linkedin-outreach` and
`email-outreach` skills' job, and both send only what the user approved.
Never call a send, approval, workflow or workspace-changing tool from here.
Two writes need the user's explicit confirmation when they ask for them:
changing buyer filters (connector only; it changes what every later read
returns) and switching the connector's workspace with `set_active_workspace`
(say which workspace an answer is from).
