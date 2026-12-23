---
name: linkedin-outreach
description: "Daily LinkedIn outreach on the user's Letterdrop leads. One-time setup with almost no questions, then a daily run that picks the people worth contacting from Letterdrop's data, researches each company, and writes a short personal connection note and follow-up messages. The user approves every message. Then, in the user's own web browser, it fills in the approved connection requests and messages for the user to send, or hands over a copy-ready list. It also drafts answers to people who replied, aiming for a meeting. Use for \"LinkedIn outreach\", \"connect with these people on LinkedIn\", \"follow up on my LinkedIn replies\", or \"run my LinkedIn outreach\". For email outreach use the email-outreach skill; for both, run both."
---

# LinkedIn outreach on Letterdrop leads

Set up once, run every weekday:

**Letterdrop leads → pick who to contact → research → write → the user
approves → send from the user's own LinkedIn (their browser, or a list they
send from) → follow up and answer replies → plain-English summary.**

Lead data comes from Letterdrop through the `competitor-monitoring` skill.
Read it first: its "Getting the data" section says how to read the leads, and
its rules decide what the data means. If you can't load another skill, these
four rules are the minimum: historic records are not current activity; buying
committee members did nothing themselves; never invent a value for a blank
field; never name a competitor in a message.

This skill works in any AI assistant that can use the Letterdrop connector. It
uses three abilities when the assistant has them, and says nothing about the
ones it lacks:
- **web search**, for company research;
- **the user's own web browser** (a browser extension, agent mode or computer
  use), for LinkedIn;
- **somewhere to save notes** (a doc, a page or a file), for remembering who
  was contacted.

---

## Rule 1: the user approves every message, and sends from their own LinkedIn
Nothing goes to anyone the user hasn't approved in the chat. Messages always
go out from the user's own LinkedIn account, never from any other account or
service.

How they go out depends on the **send mode** chosen at setup:
- **browser** (default when you can use the user's web browser and they are
  signed in to LinkedIn): after the user approves today's batch, open each
  person's LinkedIn profile, click **Connect**, add the approved note, and
  leave it **unsent**: the user presses Send. For messages and replies, open
  the conversation, type the approved text, and leave it unsent too. You
  never press Send.
- **list** (default when you can't use their browser): give a copy-ready list.
  Per person: name, title, company, profile link, then the note or message to
  paste. The user sends them and says "done", or the next run asks.

Never send more connection requests in a day than the saved daily number
(default 10, at most 20). A few personal requests a day beat a large batch.

## Rule 2: write about the person and their company
Letterdrop suggests **who** to contact and **when**. The message is about the
person, their role and their company.

Never write, in a note, message or reply:
- the name of another vendor or product, including any in the data
  (`account_vendors`, `vendor_name`, the connector's `competitors` or
  `engagedWith`), even as a question
- the name of any other person
- anything about the person's online activity, or "came across your profile"

Test: every sentence stands on a fact about their role or company.

## Rule 3: the user is a sales rep, not an operator
Never ask a technical question. No "MCP", "API", "connector", "workspace id",
"profile URL", "JSON", "priority", "stage", "buyer filters". If a decision
needs data, decide it yourself and tell them in one plain line what you
chose. Questions to the user are tappable choices with a recommended default.

**One exception:** when Letterdrop isn't connected, tell them exactly how to
connect it (see S0), with the exact click path.

Never show the user an internal value: no ids, tool names, error text from a
tool, file paths, or anything about permissions, folders or memory. Say what
it means instead. If something you tried isn't available, carry on without it
and don't mention it.

## Rule 4: only true, sourced facts about people
Personalize only from what a source returned: the Letterdrop data
(`contact_job_title`, the company, `account_confirmed_project` and job
postings with their source links), or a dated web page about their company.
Never invent a detail. If a sentence cannot be filled truthfully, cut it.
Buying Committee people (`contact_type: "Buying Committee"`) did nothing
themselves: write to them about their role and company only.

---

## Setup (first run, or when the user asks to set up)

Setup is one pass. After the user answers S1 (or taps the defaults), do S2,
S3 and today's run (D0 to D5) straight away, in the same reply when you can.
Don't stop to report progress, don't show a checklist of steps done and not
done, and don't ask "shall I continue?". Setup is finished only when the offer
is saved, the schedule is set (or the user knows how to start each day), and
today's drafts are in front of the user for approval.

### S0: decide silently
1. **Letterdrop:** follow `competitor-monitoring` → "Getting the data". If
   Letterdrop isn't connected, stop and tell the user only this: "First,
   connect Letterdrop to this app. Add a connector (some apps call it an app,
   a plugin or a custom connector) named Letterdrop with this link:
   https://mcp-extended.letterdrop.com/mcp, then sign in to Letterdrop. Then say 'set
   up my LinkedIn outreach'."
2. **Workspace:** use the workspace the connection reads (`list_workspaces`
   marks it). Say which in one line only if there are several. Never stop or
   ask the user to reconnect because of the workspace, even if its name
   differs from their company's: this setup only reads Letterdrop and
   changes nothing there. If they say it's the wrong one, then tell them to
   reconnect Letterdrop and pick the right workspace.
3. **What they sell:** call `get_knowledge_base_company_context` first. Its
   `company_description` is what they sell and `who_we_sell_to` is who they
   sell to, written by the user's team in Letterdrop: use them as they are.
   Still read 1 or 2 pages of their website (home, customers) for proof
   points such as customer names or numbers. Only when Letterdrop has no
   description: find the website (from the workspace name, the user's email
   domain, or the company the user named), read 2 to 4 pages of it (home,
   product, customers, pricing if public) and draft what they sell and who
   they sell to in two sentences each. If the user already said what they
   sell, use their words. If the site can't be read either, draft from the
   workspace name and the buyer filters (`get_knowledge_base_buyer_filters`),
   and if that isn't enough, S1's first choice becomes "In one sentence, what
   do you sell?". Never ask the user to describe their company when Letterdrop
   or their website already does. Never block on an empty buyer filter, and
   never tell the user it is empty.
4. **What has booked meetings:** call `get_outbound_messaging_insights` and
   save the result in the notes (see D2), whether or not Letterdrop has a
   description.
5. **Send mode:** **browser** if you can use the user's web browser,
   otherwise **list**.
6. **Daily number:** 10 new people a day.
7. **Notes:** use the shared outreach notes (see "Notes"). If you can't save
   anything, use the defaults next time.

### S1: one message to the user
Send exactly this shape and nothing more. No other questions, no list of what
you looked up:

> I'm ready to start your LinkedIn outreach. Each morning I'll pick who to
> contact from your Letterdrop leads and write the messages. Nothing goes out
> until you approve it.
>
> Four quick choices:
> 1. I'll describe what you sell as: "<two sentences>". **Use this** (recommended) / Change it
> 2. New people per day: **10** (recommended) / 5 / 20
> 3. Who to contact: **People showing buying signals, plus decision makers at
>    their companies** (recommended) / Only people showing buying signals
> 4. How to send: **In your browser: I fill in each request and message you
>    approve, and you press Send** (recommended) / Give me a list and I'll
>    send them myself

When the description came from Letterdrop, leave choice 1 out and say
instead, in one line: "I'm using the company description from your Letterdrop
settings."

Leave out choice 4's browser option when you can't use their browser, and
just say "I'll give you a list to send each morning."

If the email-outreach skill is not set up yet, add one last choice: "Also
email these people from your email tool? Yes / **Not now** (recommended)". On
yes, run the email-outreach setup after this one.

Use the app's tappable-choice feature when it has one. If the user already
gave these answers in their message, skip S1 and say in one line what you'll
use.

### S2: build the offer
From the confirmed description, write the offer in three lines (save it in the
notes):
1. **Make money** (lead with this): how the user's product helps the
   prospect win more revenue.
2. **Save money:** what cost it cuts.
3. **Save time:** what work it removes.

Then one concrete, low-effort next step to offer (a short walkthrough, a
sample, a teardown). See "The offer" below. When the messaging insights are
ready (D2), keep the three lines about the prospect, but write them in the
words of the insights' problem patterns, and back the make-money line with
one of their social proof patterns. Take the next step from their
call-to-action patterns. One exception: when their most used call to action
asks for a short call, message 2 may ask for that call instead of a
no-meeting next step. Message 1 never asks for a meeting.

### S3: schedule
If the app can run scheduled tasks (ChatGPT calls them Tasks; Claude,
scheduled tasks; Gemini, scheduled actions), create one yourself, without
asking, for weekday mornings at 9am local time that says "run my LinkedIn
outreach". Tell the user in one line that it's set. Otherwise tell the user:
"Each morning, say 'run my LinkedIn outreach'."

### S4: first run, now
Go straight to the daily run below and finish it through D5, so the user ends
setup with today's drafts to approve.

---

## Daily run

### D0: check
Read the notes if there are any; otherwise use the defaults. Check that
Letterdrop is connected (S0 step 1) and reads the saved workspace. Never mix
two workspaces' leads.

### D1: who to contact
Read today's leads as `competitor-monitoring` → "Getting the data" says:
`prioritize_accounts` for accounts with a dated signal, then `find_accounts`
for accounts whose signals are all historic. That covers High, Medium and Low
priority. Take people from the buying committee too unless the user picked
"only people showing buying signals". Get today's number plus a margin.

Drop, and count in the summary:
- anyone already in the notes' outreach log
- current customers, accounts with an open deal, and accounts whose latest
  deal stage says "do not" contact or reach out
- anyone the team already contacted (`outreach_contacted: true`) or who
  already replied (`outreach_replied: true`)
- gatekeepers (`contact_role: "gatekeeper"`, `contact_fit: "Do not
  contact"`, or a buying committee role ending in `_gatekeeper`)
- anyone whose `recommended_channels` is set and doesn't name LinkedIn
- anyone without a LinkedIn profile link

Order: keep Letterdrop's. Merge the two lists by `account_priority` (High,
Medium, Low), keeping each tool's order within a priority, and within a
company take its people in the order given (Strong fit first). Never re-rank
by stage, signal type or date. At most 2 people per company, counting anyone
at that company already in the outreach log. A historic-only account's
signal has no date: never call it recent.

If the email-outreach skill also runs for this user and today's list is
already in the notes, use that same list so both channels reach the same
people.

### D2: learn what has worked
Use the messaging insights in the notes, from
`get_outbound_messaging_insights`; call it again when the saved copy is more
than a week old. When its `status` is `ready`, it lists what the team's own
outbound messages that booked meetings have in common: patterns for the
opener, the problem named, what makes the product different, social proof
and the call to action, with example messages. In D4, open the way its
openers open, name the problems it names, cite its social proof, and ask the
way its calls to action ask, inside the writing rules, lengths and sequence
here. Its `segments` group the same messages by who they went to (a
`persona` and a `company_type`): for each person, use the segment that fits
their title and company before the overall patterns, treat one with a
`message_count` of 1 or 2 as a hint, and use the overall patterns when none
fits. Its examples are style references: never send or lightly edit one.
Placeholders such as `{first_name}` and `{company}` stand for another
prospect.

Only when its `status` is not `ready` (or the tool isn't there, or the call
fails) and the user's CRM or email tool is connected to this app, look at a
few messages that led to booked meetings and note what they had in common
(length, opening, question asked).
Otherwise use "The sequence" below as is. Never copy another prospect's
details.

### D3: research
Per company, find one dated, sourced fact from the last 6 months that makes
the timing make sense (funding, launch, new leader, hiring, expansion):
1. `account_confirmed_project` and job postings from the Letterdrop data
   (`get_account_brief` has both), each with a link and date. Never use a posting's competitor mentions.
2. Web search for news about the company.

Per person: their job title from the Letterdrop data. Note the source link
and date of every fact you will use.

### D4: write
Per person, following "Writing rules" and "The sequence" below:
- a **connection note** (at most 200 characters, no pitch)
- **message 1**, after they accept (one question, under 400 characters)
- **message 2**, 3 to 4 days after message 1 if no reply (the offer, under
  400 characters)

Check every draft against the checklist in "Writing rules". Fix any failure;
never show a draft that fails.

### D5: approve, then send
1. **Show today's batch in one message:** per person, one line on who they are
   and why the timing fits, then the note or message. End with:
   "**Send these** (recommended) / Change some / Skip today".
2. On "Change some", apply the edits and show only what changed.
3. On approval, by send mode:
   - **browser:** for each new person, open their profile. If it shows
     **Pending** or a **Message** button and no **Connect**, they're already
     invited or connected: skip the request and note it. Otherwise click
     **Connect** (it can sit under **More**), choose **Add a note**, paste
     the note, and leave it unsent for the user to press Send. Open each
     person in its own tab so the user can go through them. For message 1
     and message 2, open the conversation, type the approved text, and leave
     it unsent. Stop at the daily number.
     If LinkedIn shows a warning, a limit message or a security check, stop
     right away and tell the user in one line.
   - **list:** give the copy-ready list (Rule 1).
4. Record each person in the outreach log with today's date and the step.

Which step each person is on:
- **new:** connection request with the note.
- **request sent at least one day ago:** check in the browser whether they
  accepted (a **Message** button and no **Pending**). If yes, message 1. If
  not after 21 days, drop them. In list mode, ask the user once in the
  summary who accepted.
- **message 1 sent 3 to 4 or more days ago, no reply:** message 2.
- **replied, or two messages sent:** no more sequence messages.

### D6: replies
- **browser:** open LinkedIn messaging and look for new replies from people in
  the outreach log. Leave every other conversation alone.
- **list:** ask in the summary: "Did anyone reply? Paste their message and
  I'll write your answer."

For each reply:
- Read the whole thread. If they named a problem, reflect it back in one short
  line, in their words. Then answer their question.
- If they're interested, offer the next step from the offer and ask for a
  time ("Would Tuesday or Wednesday work for 20 minutes?").
- If you don't know an answer (a price, a rollout time, a customer story),
  don't guess and don't leave a blank like "[X weeks]". Say it depends on
  their setup and that you'll cover it on the call.
- If they say no or "not now", thank them and stop.
- If they ask to stop, never message them again.
- Show the answer for approval, then type it in the browser (unsent) or give
  it to copy.
- Follow "Writing rules": short, plain, no AI slop.

### D7: summary
End every run with a short summary in plain words:
- how many people were found, contacted for the first time, followed up, and
  answered
- how many were skipped and the main reasons
- in browser mode: "Your connection requests and messages are filled in,
  one tab each. Press Send on each one." In list mode: the list.

---

## Notes
Scheduled runs start fresh sessions, so settings and the outreach log live
outside the chat, in one place shared with the email-outreach skill, named
`Letterdrop Outreach - [Company]`. Pick the first that works, silently: a
Google Drive doc, a doc in the assistant's own docs feature, a Notion page,
or a `letterdrop-outreach/` file in a folder the assistant can write to. Test
with a write-then-read before relying on it.

It holds: what they sell, who they sell to, the offer, daily number, who to
contact, send mode, the workspace name, the messaging insights (their
`generated_at` and patterns), the outreach log (per person: name,
company, profile link, step, date), and, when both channels run, today's list
with its date. **Never put a password or key in it.**

If nothing can be saved, each run asks the user in the summary for anything it
needs (who accepted, who replied).

## Limits
- Never send more connection requests in a day than the saved daily number.
- Never contact the same person twice for the same step.
- Never press Send on a connection request, message or reply. The user
  sends each one.
- Never type a password, and never sign in for the user. If LinkedIn asks for
  a sign-in or a security check, stop and ask the user to do it.
- Never change the user's Letterdrop settings.

---

## Writing rules

Every note, message and reply follows these. Check each draft against the
checklist at the bottom before showing it.

### Voice
- Plain words, short sentences, like texting a peer at work. A lowercase
  "hey" is fine on LinkedIn.
- One question per message.
- Specific beats general: a dated fact about their company beats "love what
  you're building".
- Personalize with facts, not flattery.

### Never
- AI slop: "hope this finds you well", "I wanted to reach out", "in today's
  fast-paced world", "game-changer", "cutting-edge", "unlock", "leverage",
  "supercharge", "synergy", "revolutionize", rule-of-three padding, a summary
  sentence that repeats the message.
- Dashes used as punctuation (the long — or – kind). Use a period, comma or
  parentheses.
- A price, price range, discount or budget figure. If a prospect asks what it
  costs, say it depends on their setup and offer to cover it on a short call.
  Funding news ("raised $40M") is fine.
- Anything Rule 2 rules out, including any other vendor's name.
- Claims about results that the user did not give you. Use only proof points
  from the user's own company description, website or the messaging
  insights' social proof, quoted as they wrote them.
- A pitch in the connection note. The note never mentions the user's product,
  company or what they sell, and never says "I saw", "I noticed" or "came
  across". Bad: "saw you're leading the move to self-serve analytics, that's
  the problem we work on at Acme". Good: "hey Dana, moving a whole company to
  self-serve analytics is a big lift. Happy to connect."
- Links in the connection note or message 1.
- Describing what the user sells by its features. Describe the outcome for
  the prospect instead ("reach accounts while they're choosing a tool").

### Lengths
- Connection note: at most 200 characters (LinkedIn's free-account limit).
- Messages and replies: under 400 characters.

### Checklist (every draft)
1. Under the length limit.
2. No long dash, no price, no hype word from the list above.
3. No reference to the person's online activity, no "I saw" or "I noticed",
   and no other vendor's name.
4. The connection note does not mention the user's product or company.
5. Message 1 uses their first name and asks one question.
6. Every fact about the person or company came from a source you can name
   (their post, the Letterdrop data, a job posting, a dated web page).
7. A Buying Committee person's draft talks only about their role and company.

## The sequence

Use this shape unless the messaging insights or the user's own
booked-meeting threads (D2) show a better one.

### Connection note (no pitch)
One specific, true line about them or their company, then "happy to connect".
Or no note at all if nothing specific is true.

> hey Jordan, congrats on the Series B. Growing the North America team is a big
> step. Happy to connect.

### Message 1 (after they accept)
Thank them, then ask one question about the problem the user's product solves,
in the prospect's world. Never name a competitor or vendor.

> thanks Jordan. Quick one: with the new reps starting, how are you getting
> them ramped on demos?

### Message 2 (3 to 4 days later, no reply)
"Reason I asked:" plus the make-money line of the offer, then the low-effort
next step (or the short call, per S2) as a yes/no question.

> Reason I asked: we help sales teams get new reps running live demos in their
> first week. Happy to send a 2-minute video of how that would look at
> Northpeak. Want it?

(In these examples the user sells a demo-training tool and Northpeak is the
prospect. Use the user's own offer, never these words.)

### Replies
- Answer what they asked first, in their words.
- Interested: offer the next step and two concrete times.
- "Not now": thank them, ask if a check-in next quarter is OK, stop.
- "Stop" or anything negative: thank them and never message again.
- Reply on the same day they wrote. People match your urgency.

## The offer

The offer helps the prospect finish a project that matters to them. Rank what
it does for them in this order, and lead with the first:

1. **Make money:** more revenue, more deals won, faster pipeline.
2. **Save money:** lower spend, fewer tools, less waste.
3. **Save time:** less manual work for their team.

Write each as one plain sentence about the prospect, not about the user's
product ("your reps get into deals earlier", not "our AI platform detects").

Then pick one low-effort next step the prospect can say yes to without a
meeting: a free sample, a short teardown of their setup, a 2-minute video. The
meeting ask comes after they show interest, never in message 1. The one
exception is in S2: message 2 may ask for a short call when that is the
team's most used call to action in the messaging insights.

Source everything from the user's own company description, who-they-sell-to
text, website and the messaging insights' social proof. If a claim (a
customer name, a number) is not written there, do not use it.
