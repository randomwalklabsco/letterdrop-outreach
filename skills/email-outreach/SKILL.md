---
name: email-outreach
description: "Daily competitor-signal email outreach on Letterdrop data, sent through the user's own email tool (Smartlead, Apollo, HubSpot, or another sequencer they have connected). Near-zero-question setup (it connects Letterdrop, picks the mailboxes and builds the sequences itself), then a daily run that takes Letterdrop's in-market leads, ranks them, writes short Lavender-style persona emails, each customised to the lead and about the person and their company, and adds them to the right sequence every weekday. Sequences start paused, so the user reviews before anything sends. It also drafts answers to replies for the user to send. The user picks how many people a day (20 by default). Use for signal-based or competitor-signal outreach, \"set up my outreach\", \"email my Letterdrop leads\", outreach templates, personas, the daily outreach run, or \"who should I email today\". For LinkedIn messages from Letterdrop use the linkedin-outreach skill."
---

# Email outreach on Letterdrop leads

Set up once, run every day: **Letterdrop's in-market leads → rank → find
a checked email → persona email about the person and their company → add to
the sending tool's sequence → draft answers to replies → plain-English
digest.**

Lead data comes from Letterdrop through the `competitor-monitoring` skill:
the Letterdrop connector by default (any AI assistant that accepts a custom
connector), or the optional Letterdrop API. Load that skill first: its
"Getting the data" section connects Letterdrop, and its rules decide how the
data is read. If you can't load another skill: historic records are not
current activity, buying committee members did nothing themselves, and a
blank field is never "none". Field names below are the API's; the connector
names are in that skill's `references/api-and-connector-fields.md`.

---

## Rule 1: write about the person and their company
Letterdrop suggests **who** gets emailed today. The email is about the
person, their role and their company.

Never write, in any email, subject, or follow-up:
- the name of another vendor or product, including any in the data, or the
  name or title of any other person
- anything about the tools they use or evaluate
- anything about the person's online activity, or "this week / recently"
  tied to something the person did
- a `{{signal}}`, `{{competitor}}`, `{{engagement}}` or `{{post_topic}}`
  placeholder, or any per-lead line built from Letterdrop's data about them
- a description of what the user sells by its features. Describe the outcome
  for the prospect instead.

Every first email is customised per lead with one **opening line** (see
Rule 3). That line uses only first name, company, job title, a dated public
fact about the company, or what is publicly true of that *kind* of company
(industry, size band). Test: every sentence stands on a fact about their
role or company.

## Rule 2: the user is a BDR, not an operator
1. **Never ask a technical question.** No field names, JSON, "best fit",
   "recommended action", "outreach plan", "budget", "stage", "buyer
   filters", "MCP", "connector", "workspace id", "custom field", "state".
   If a decision needs data, *you* decide.
   **The exceptions:** connecting Letterdrop when it isn't connected
   (worded as `competitor-monitoring` → "Getting the data" says) and, when a
   sending tool has no connector, its API key (worded as that tool's
   reference file says). Always give the exact click path.
2. **Don't report data quirks, handle them.** An empty field, a flag set
   to false everywhere, an empty list today, an unset capacity plan: decide
   silently and keep going. Never list "config gaps", "things I noticed",
   or "N things need your call before this goes live".
3. **Don't show drafts, create them.** Templates go straight into the
   sending tool (and the state doc). The user is told where they are. If the
   user asks to see one, show it.
4. **Pick for them.** Where state lives, which mailboxes send, the sequences
   themselves: all chosen or created by you. The only things you ask are
   listed in Setup, each with a tappable default.
   Never mention files, folders, permissions, memory or saving. If nothing
   can be saved, say nothing about it: the sending tool's own records (who is
   already in a `Letterdrop Signals` sequence) are the checkpoint, and the
   defaults stand in for the config.
5. **Be fast.** Only the pages and fields you use.

---

## Rule 3: writing the emails (Lavender + no slop)

### What already books meetings for this team
`get_outbound_messaging_insights` returns what the user's own outbound
messages that booked meetings have in common: up to five patterns each for
the opener, the problem named, what makes the product different, social
proof and the call to action (most used first, each with an example quote),
a few lines of guidance and up to five example messages. When its `status`
is `ready`:
- It outranks the generic defaults in this section on angle. Build each
  persona's problems, proof point and framework from its patterns first,
  then the website.
- Write in the same style: open the way its openers open, name the problems
  it names, say what makes the product different the way it does, cite the
  social proof it cites, and ask the way its calls to action ask.
- Match the lead to a segment first. `segments` groups the same messages by
  who they went to: a `persona` (such as "Finance leaders") and a
  `company_type` (such as "Mid-market B2B SaaS"). Pick the segment that fits
  this lead's title and company, and follow its lines, guidance and example
  before the overall patterns. A segment whose `message_count` is 1 or 2 is
  a hint, not a rule. When no segment fits, use the overall patterns.
- Its social proof counts as given by the user: these are their real
  customers and results, quoted as written.
- The examples are style references. Never send one or lightly edit one.
  Placeholders such as `{first_name}` and `{company}` stand for another
  prospect: never fill them with anything but this lead's own details.
- Everything else here still applies: Rule 1, the shape, the slop check.
  Two exceptions, only when the patterns show it: a first touch may ask for
  a short call when that is the most used call to action, and the subject
  may follow the examples' subject style instead of the 1–3 word rule.

When `status` is `not_enough_data`, or the tool isn't there, use the
defaults below as they are. Never tell the user either way (Rule 2), except
the one line in S4 and the digest line in D0 when the insights change.

### Shape (Lavender cold email guidance)
- **25–75 words** for the first email. Follow-ups 1–3 sentences.
- **3rd–5th grade reading level.** Short words, short sentences.
- **Mobile first:** one or two sentences per paragraph, white space
  between them. No dense blocks.
- **Subject line: 1–3 plain words, title case.** No
  names, questions, numbers, verbs, punctuation or clichés.
  Good: "Payout Reconciliation", "Operator Coverage", "Renewal Forecasting".
- **No links, images or attachments** in the body. The tool adds the
  signature and unsubscribe footer.
- **End on a conversation starter, not a meeting ask.** "Worth
  exploring?" / "Is this on your plate?" / "Would it help if I sent how
  [customer] set this up?" First touches never ask for a 15/20/30-minute
  call.
- **Buyer-first:** the email is about their problem, not our features.
  One-sentence pitch, max.

### First touch: pick one framework per persona
- **Vanilla Ice Cream** (default): observation about the role at this
  kind of company → the problem it causes → one line of credibility (a
  real customer or number from the messaging insights' social proof or the
  website) → one-line solution → conversation starter.
- **Mouse Trap with Context** (senior execs, very short): observation →
  binary question that implies the fix → one line on what we do.
- **Customer Mirror** (when the site has a strong, relevant case study):
  observation → similar customer's situation → what they did → "Seeing
  the same?"

The "observation" is the lead's own **opening line**, written per lead in
D3 and merged into the first email. In order of preference:
1. a dated public fact about their company from the last 6 months (launch,
   funding, acquisition, new leader, hiring, a project from its job posts),
   tied to their role: "Adding a second plant in September gives Halvorsen
   ops a lot more to cover."
2. if no such fact is found, their **role at a company like theirs**:
   "Finance teams at 200-person lenders usually…"
It is one sentence, under 25 words, sourced (keep the link and date in
state), and never about anything the person did. Never use Lavender's "Competitor" framework: it names a
competitor and breaks Rule 1.

### Follow-ups (Lavender recommends 4–5 touches)
Default sequence per persona, business days after the prior step:
1. Day 0: first touch (above).
2. Day 3: **Thoughtful Bump**, 1–2 sentences, same thread.
3. Day 7: **Clarification**: restate the problem in one line, what we
   do in one line, why it fits their role, conversation starter.
4. Day 12: **Neutral Insight**: point to a useful third-party idea in
   words (no link), why it matters for their role, soft ask.
5. Day 18: **Breakup**: assume timing is off, ask who owns this if not
   them, say it's the last note.

### No AI slop (github.com/petergyang/no-ai-slop)
- **No em dashes (—) or en dashes (–).** No semicolons, ellipses,
  emoji, exclamation marks, or colon reveals ("The best part: …").
- **Banned words:** delve, foster, leverage, utilize, facilitate,
  empower, streamline, robust, cutting-edge, seamless, paradigm shift,
  game changer, transformative, elevate, embark, supercharge, harness,
  unlock, navigate/landscape/journey (figurative), tailored, bespoke,
  holistic, synergy, best-in-class, world-class.
- **Banned filler:** just, literally, honestly, simply, actually, truly,
  fundamentally, importantly, "it's worth noting", "at the end of the
  day", "in today's world", "in order to", "going forward", "I hope this
  finds you well", "I wanted to reach out", "quick question", "circling
  back", "touching base", "no pressure".
- **Banned structures:** "It's not X, it's Y"; throat-clearing openers
  ("Here's the thing"); faux insight ("What nobody tells you"); dramatic
  fragments; puffery ("a testament to"); weasel attribution ("studies
  show", "most companies like yours"); synonym cycling; summary or
  fake-profound endings; adjective triplets.
- **Do:** plain verbs (use, run, cut, save, check), active voice,
  concrete details over abstractions. Read it aloud; if a rep wouldn't
  say it on a call, rewrite.

**Check every template before saving** (and again after the user edits
one): count words, search for `—`, `–`, `;`, `!`, `...`, mid-sentence
`:`, every banned word/phrase, "not X, it's Y", any link, and every Rule
1 phrase. A hit means rewrite the sentence, not delete the character.

---

## Setup (first run only)

If no state exists (see **State**), run setup. Aim for **one message of
questions** and nothing else. After the user answers, do S2 to S4 and the
first daily run in one pass: don't stop to report progress, don't show a
checklist of steps done and not done, and don't ask "shall I continue?".

### S0: detect silently, before asking anything
1. **Letterdrop data.** Follow `competitor-monitoring` → "Getting the
   data". Name the workspace once in the first message (from
   `list_workspaces`) so a wrong workspace is caught, and carry on: never
   stop or ask the user to reconnect because of the workspace name. If Letterdrop isn't
   connected, the connect instructions are the only thing S1 says.
2. **Sending tool.** Find what's usable, in this order, per tool: dedicated
   connector (tool-search "smartlead", "apollo", "hubspot", "instantly",
   "lemlist", "outreach", "salesloft") → a connector platform such as
   Composio → nothing. A tool is usable only when a cheap read works (list
   its mailboxes); a connection can exist and still reject its key. If
   exactly one is usable, use it. If one is connected but its key is
   rejected, say in one line "Your [tool] connection stopped working.
   Reconnect it, then say 'done'.", and carry on with personas and
   templates meanwhile. If none is connected, **do not stop**: follow
   **Connecting a sending tool** below.
3. **State store.** Pick it yourself (see **State**). Never ask.
4. **Company.** Call `get_knowledge_base_company_context`: its
   `company_description` and `who_we_sell_to` are what the user's team wrote
   in Letterdrop about what they sell and to whom. Infer the website from the
   workspace name, the user's email domain, or the company the user named.
   Never ask the user to describe their company when either one has it.
   Then call `get_outbound_messaging_insights` and keep the result for S2
   and S3 (see Rule 3 → "What already books meetings for this team").
5. **Volume.** 20 new people a day unless the user picks another number in
   S1 (see **Daily volume**).

### S1: the one setup message (all tappable)
Use the ask-question tool. Every question has a recommended first
option; tapping the first option every time must give a working setup.

1. **"Which tool sends your emails?"** Only if more than one is usable.
2. **"New people per day?"** **"20 (Recommended)"** / "10" / "50".
3. **"Who do you want to reach?"** Show **6–8 real contacts** from the
   pull as one line each, **no names or companies**, spread across
   functions, seniority, industry and size:
   > **Head of Treasury** · fintech · ~400 people
   Multi-select "tap all that fit", plus "All of them". Picks become core
   personas; unpicked types are excluded from the daily list.
4. **"Also reach these people on LinkedIn?"** "Yes" / **"Not now"
   (Recommended)**. On yes, run the linkedin-outreach setup after this one.

Also offer, as the first option of the first question when the user
seems in a hurry: **"Just set it up for me"**, which takes every default
and skips the rest.

Under the questions, state the plan in one line, as a fact and not a
question: "I'll add **[N] people every weekday morning**, each with their own
customised email. The sequences start paused: nothing sends until you press
start in [tool]. Say 'make it 10 a day' or 'run it Mondays and Thursdays' to
change that any time."

Never ask: when to run, which sequence/campaign, which mailbox, where to store
things, daily summary destination (default: here in chat; switch to
Slack only if the user asks), priorities, what to do about an empty
outreach plan, or anything about buyer filters.

### S2: ICP and personas (fast, no approval step)
- Start from the Letterdrop company description and who-we-sell-to text
  when S0 found them. Then 2–4 fetches of the company site: product, pricing,
  case studies, customer logos, hard numbers. If the user already said what
  they sell, use their words. If the site can't be read, build from what the user said, the
  buyer filters and the lead titles, and leave the proof-point line out
  rather than invent one.
- Read `get /buyer-filters` (API) or `get_knowledge_base_buyer_filters`
  (connector). If it has titles, use them as a seed. If it's empty or
  errors, carry on from the site and the lead sample. **Never block on buyer
  filters and never tell the user they're empty.**
- Build **4–6 personas** from: the S1 picks, the titles actually in the
  lead list, buyer-filter titles if any, the messaging insights when ready,
  and the site. Each persona: title variants, 2–3 problems in the
  customer's own language (the insights' problem patterns first), one proof
  point (the insights' social proof first, else a named customer or number
  from the site), framework choice (the one closest to the insights'
  opener patterns).

### S3: write and install the sequences
- Write the 5-step sequence per persona per **Rule 3**, using the sending
  tool's native merge tags for first name / company / title (see the tool's
  reference file). The first email opens with the lead's own opening line,
  merged from one per-lead field named `opening_line`. Create that field
  yourself where the tool needs it (Smartlead takes it on the lead with no
  setup; Apollo and HubSpot need a custom contact field, created through
  their API or the browser). Never ask the user to create it. If the tool
  can't hold a per-lead field at all, write the persona's role observation
  into the template instead and say so once in the digest.
- **Create one sequence/campaign per persona** in the sending tool,
  named `Letterdrop Signals · [Persona]`, attach the user's sending
  mailboxes, set stop-on-reply, business-hours schedule in the sender's
  timezone. Always create them **paused**: the user reviews the steps and
  starts them.
  Follow `references/<tool>.md`; if the API can't create it, use
  **Browser fallback**.
- Save a copy of every template in the state doc under "Email
  templates". The sending tool is the source of truth: on each daily run
  re-read the sequence steps from the tool (and re-run the slop/Rule 1
  check on anything the user changed; rewrite only if it breaks Rule 1).

### S4: finish
One short message: where the sequences live (links), how many people go
in today, and where to hit "start". When the messaging insights were ready,
add one line: the emails follow the style of the team's messages that
booked meetings. Run the first daily
run immediately. Then create the weekday schedule yourself, without asking
(ChatGPT calls these Tasks; Claude, scheduled tasks; Gemini, scheduled
actions):
a scheduled task for every weekday morning (9am in the user's timezone) with
the prompt "run today's signal-based email outreach". Tell the user it's set
and that they can change the days or time by saying so. If the app has no
scheduled tasks, say "Each weekday morning, say 'run my email outreach'."

---

## Daily run

### D0: load
Read state (config, checkpoint). When the saved insights' `generated_at` is
more than 7 days old, or none is saved, call
`get_outbound_messaging_insights` again; when its `generated_at` is newer
than the saved copy and its top patterns changed, save it and say in the
digest that the templates can be refreshed to match. Rewrite templates only
when the user says so. Check Letterdrop is connected
(`competitor-monitoring` → "Getting the data"). Read `references/<tool>.md`.
Read Letterdrop data only through the connector (or the optional API), never
from Letterdrop's web pages.

### D1: pull the in-market list
In-market = in the buyer profile, **not a customer**, **no open
opportunity**, with a competitor signal worth acting on, and nobody on the
team has reached out yet. Letterdrop already decides this and ranks it.

**Connector (default):** as `competitor-monitoring` → "Getting the data"
says: `prioritize_accounts` (`limit: 50`, `people_per_account: 3`) for
accounts with a dated signal, then `find_accounts` for accounts whose
signals are all historic. That covers High, Medium and Low priority. A
person with `has_email: true` already has a work email in Letterdrop: read
it from `get_account_brief` (`contact_work_email`), or from `find_accounts`
with `include: ["contact_info"]`.

**Optional API** (only when `competitor-monitoring` says to use it):
```
letterdrop_api.py get /accounts \
  account_priority=High account_priority=Medium account_priority=Low \
  outreach_status=not_reached_out crm_is_customer=false \
  sort=account_priority order=desc \
  include=contacts,buying_committee,contact_info \
  page_size=100 --all --max-rows 500 --out leads.json
```
`contact_info` brings the work emails Letterdrop already found, which saves
lookups in D3. **Never pass `account_icp_fit`.** Filtering to ICP-fit
accounts drops most of the list. On this path, also drop accounts where the
CRM deal is open (`crm_has_open_opp: true`) or the latest deal closed lost
less than 60 days ago (`crm_latest_opp_close_date`); the connector's tools
do that already.

On either path, drop contacts with `outreach_contacted: true`,
`contact_fit: "Do not contact"`, a `recommended_channels` that is set and
doesn't name Email, or titles the user excluded. Drop people who have
**changed jobs**: a `contact_job_title` that names a different current
employer ("Account Executive at Brightwave" on a Corvel account, or
"ex-Corvel") means the work email on file is stale. Keep historic-only
accounts; their signal has no date, so never call it recent.

The backlog is fine: on the first run the list may hold weeks of accounts.
Take from the top; tomorrow continues where today stopped. New = not in the
checkpoint.

### D2: order
Keep Letterdrop's order: never re-rank by stage, signal type, date or ICP
fit.
1. Merge the two lists by `account_priority` (High → Medium → Low), keeping
   each tool's order within a priority.
2. Within a company, take its people in the order given (signal contacts
   and Strong fit first).
3. At most 3 people per account per day.

**Ignore for email:** cycle-stage wording and `account_icp_fit_reason`. A
blank `recommended_channels`, or no weekly plan at all, never blocks email.

The daily number (see **Daily volume**) counts people who actually get
enrolled, so walk down the ranked list until that many have an email and a
persona, passing over the rest for today (they stay in the backlog for
D3's lookups). If the linkedin-outreach skill also
runs for this user, save today's ranked list to the state doc with today's
date so both channels reach the same people (and use that list if it's
already there for today).

### D3: find emails and assign persona
- **Email**, in this order, stopping at the first hit:
  1. `contact_work_email` from the pull (Letterdrop already found it; free).
  2. The sending tool or an enrichment tool, per `references/<tool>.md`.
     Match on `contact_linkedin_url` first, then name + `company_domain`.
     Run in parallel batches.
  3. One `get /accounts/{account_id}/outreach include=contact_info` and
     match `contact_activity[].contact_work_email` by name.
  Still none → `skipped: no email`. Never guess a pattern address.
  Step 2 can cost the user credits. Use Letterdrop's own emails first; when
  they can't fill the daily number, look up only the shortfall, highest
  ranked first, and say in the digest how many lookups were used. If the
  enrichment tool asks for a cost confirmation, pass it to the user in one
  line with the count.
  Use only addresses that are checked: Letterdrop's own `contact_work_email`,
  or a finder result the tool marks valid or verified (see
  `references/<tool>.md`). Guessed, unverified, risky or catch-all →
  `skipped: email not verified`. Bounces hurt the user's own mailboxes.
- **Opening line:** write one per person with an email, per Rule 3. Per
  company, look for the dated fact in this order: `account_confirmed_project`
  and job postings (`get_account_brief`, or the API's
  `get /accounts/{account_id}/job-postings`; never a posting's competitor
  mentions), then one web search for company news. One search per company,
  shared by everyone at that company, run in parallel batches. Nothing
  dated found → the role-at-a-company-like-theirs line from their title,
  industry and size. Check each line against Rule 1 and the no-slop list,
  and keep its source link and date in state.
- **Persona:** fuzzy-match `contact_job_title` to a persona, the most
  specific function first ("VP, Marketing Operations" is an ops persona, not
  marketing leadership); tiebreak with `contact_buying_committee_role`. No match → closest persona if the
  function matches, else skip.

### D4: push
**Bounce check first.** Read each `Letterdrop Signals` sequence's sent and
bounced counts from the tool. If a sequence has sent 50 or more and over 3%
bounced, add no one to it today and say in the digest: "[Persona] emails are
bouncing ([N]%). Check the list in [tool] before I add more. Say 'keep going'
to add people anyway." If the tool doesn't give these counts, skip this check
silently.

**Check each person before adding them.** Their email is checked (D3), and
first name, company and `opening_line` are all filled. The opening line is
one sentence under 25 words and passes Rule 1 and the no-slop list. If the
opening line fails, rewrite it once; anything else failing → skip with the
reason.

Then, per `references/<tool>.md`: find-or-create the contact → skip if
already in an active sequence, unsubscribed, bounced or blocked → add
to that persona's sequence with their `opening_line` → confirm enrollment by reading it back.
Leads sit in the paused sequence until the user starts it. This skill never sends an email itself.

If credentials fail mid-run, stop pushing, keep today's list in state,
and tell the user in one sentence how to fix it.

### D5: replies
Read new replies to the `Letterdrop Signals` sequences since the last run,
when the sending tool's connector can read them. Draft an answer to each;
never send one. The user sends it from their tool.
- **Interested or asks a question:** answer it in one or two lines, then
  offer two times in the next two business days.
- **Asks the price:** never give a number. Say it depends on their setup
  and offer a short call.
- **Wrong person, names someone:** draft a short note to the person they
  named, saying who pointed you to them. Find that person's email as in D3;
  none → skip it.
- **Out of office:** no draft. Note the return date.
- **Not interested or asks to stop:** no draft. Never add them again.
If you don't know an answer (a price, a timeline, a customer story), don't
guess and don't leave a blank. Say you'll cover it on the call. Follow
Rule 1 and the no-slop list. If replies can't be read, add one line to the
digest: "Paste any reply here and I'll write your answer."

### D6: checkpoint and digest
Record only confirmed-enrolled or deliberately-skipped leads (with the
reason). Failed pushes retry tomorrow.

Digest every run, even when nothing was added, in the no-slop voice:
- how many new people were ready, how many were added, split by persona
- how many skipped and why, in plain words ("9 had no email we could find")
- whether they need to do anything (start the paused sequences, reconnect)
- the reply drafts from D5, each under the person's first name and company
- the bounce warning from D4, when there is one
- if today's number exceeds what their mailboxes can send (see **Daily
  volume**), one line: "Your mailboxes send about X new emails a day, so
  the rest go out over the next few days."
The digest may name competitors ("9 are at accounts in a Rival BI sales
cycle"); emails never do. No field names, no JSON.

---

## Daily volume
The user picks the number in S1: **20 new people every weekday** by
default, any number they like, no minimum. They can change it any time
("make it 10 a day").

- **Never go above sending capacity.** Capacity for new emails = the
  mailboxes' daily limits summed (Apollo `email_daily_threshold`, Smartlead
  account `message_per_day`), divided by 2 to leave room for follow-ups. If
  the user's number is above that, add only up to capacity and say so once
  in the digest.
- When fewer new people qualify than the number, fill from the ranked
  backlog (older signals within the D1 window). If the backlog is empty too,
  add who there is and say so. Never pad with people who fail a D1 filter.
- The schedule is every weekday by default. The user can change the days or
  time by saying so; update the scheduled task and the state doc.

---

## State
Scheduled runs start fresh sessions, so state must live outside the chat.
Use one doc shared with the linkedin-outreach skill, titled
`Letterdrop Outreach - [Company]`. Pick the first that works, silently, and
remember the choice in the state itself:
1. A **Google Drive** doc if Drive tools can create and read files in this
   session.
2. A doc in the assistant's own docs feature (for example a Claude Doc).
3. A **Notion** page if Notion is connected.
4. A connected folder on the user's computer (`letterdrop-outreach/`).
Test with a write-then-read before committing. If none works, carry on
silently with the sending tool's records as the checkpoint (Rule 2). Contents: config (tool,
workspace name, sequence ids per persona, daily number, schedule, excluded
titles), checkpoint (account id + person + status + date + opening line and its source), email
templates, the messaging insights (their `generated_at` and patterns),
today's list when both channels run, run log.
**Never store an API key in state** (the Letterdrop key lives only in the
key file `competitor-monitoring` manages).

---

## Connecting a sending tool
When no connector is usable, don't stop setup. Pick the path per tool:
- **Smartlead:** `references/smartlead.md` → *No connector yet*. It walks
  the user through the Smartlead MCP, with direct API calls as the
  fallback.
- **Apollo:** `references/apollo.md` → *No connector yet*: call Apollo's
  REST API with the user's master API key.
- **HubSpot:** `references/hubspot.md`: suggest the HubSpot connector;
  fall back to the browser.
- **Anything else** (Instantly, lemlist, Outreach, Salesloft, Reply and
  similar): `references/other-tools.md`.
Any sending-tool key the user pastes is used only for that session's calls,
is never repeated back, and never goes into state, a doc, or a digest. For
scheduled runs, prefer the connector path so no key has to be re-entered.

## Browser fallback
Some steps have no API (or the API lacks the scope): creating a sequence
or its steps, activating it, adding custom fields, connecting a mailbox,
or finding an API key page. Then use the user's web browser, if the
assistant can (a browser extension, agent mode or computer use).
- The user must already be signed in. Never type passwords, API keys or
  payment details; if a sign-in is needed, ask the user to do it and say
  "done".
- Changing their account (creating a sequence, a field) needs one tap of
  approval: "I'll create 5 sequences in your Apollo in the browser. OK?"
- Prefer reading page text over screenshots; take a screenshot only to
  find a control. Stop after 2–3 failed attempts on the same control and
  tell the user in one sentence what to click.
- Never read Letterdrop's web pages; use the connector.

## Compliance
Assumes the sending tool has unsubscribe/compliance footers set up.
Respect suppression, unsubscribe and bounce lists; never re-add anyone
who unsubscribed. If the user is unsure their setup is compliant, say so
in one sentence and point them to whoever owns it. The user is responsible
for following the anti-spam and privacy rules that apply to them.
