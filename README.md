# Letterdrop Outreach

Your AI assistant works your Letterdrop leads every day: it picks who to
contact, researches them, writes LinkedIn messages and emails, and answers
replies to book meetings. **Nothing goes out until you approve it.**

## Install

About 2 minutes. You paste one link and sign in. No API key, nothing to code.

### Claude (web or desktop)

1. **Connect Letterdrop.** In Claude, open **Customize**, then
   **Connectors**, then click **Add custom connector**. Name it
   `Letterdrop`, paste this link and click **Continue**:
   ```
   https://mcp-extended.letterdrop.com/mcp
   ```
   Sign in to Letterdrop and pick your workspace.
2. **Add the plugin.** Open **Customize**, then **Plugins**, then **Add**,
   then **Add marketplace**. Paste this and confirm:
   ```
   randomwalklabsco/letterdrop-outreach
   ```
   Find **letterdrop-outreach** under **Discover** and add it.
3. **Start.** In a new chat, say **"Set up my LinkedIn outreach"** or **"Set
   up my email outreach"**.

On a Claude Team or Enterprise plan, an admin can add both once for
everyone.

### ChatGPT, Gemini and other assistants

1. **Connect Letterdrop.** Add a custom connector with the link
   `https://mcp-extended.letterdrop.com/mcp` and sign in. Where to find it:
   - **ChatGPT** (web): **Plugins**, then **+**, then **Add custom MCP
     server**. On Business and Enterprise plans an admin adds it once for
     the workspace.
   - **Gemini** (personal Google account; work and school accounts can't
     add connectors): **Customize**, then **Connectors**, then **+ Custom**.
     Start each message with `@Letterdrop` so Gemini uses it.
   - **Grok** can't connect yet: its custom connectors don't let you sign
     in.
   - Others: look for "connectors", "apps" or "custom MCP server" in the
     settings.
2. **Start.** In a new chat, copy and send this line:
   ```
   Set up my LinkedIn outreach using github.com/randomwalklabsco/letterdrop-outreach
   ```
   For email, send the same line with "email" instead of "LinkedIn". On
   later days, send "Run my LinkedIn outreach using
   github.com/randomwalklabsco/letterdrop-outreach".

Your assistant reads the instructions from that link itself, so there is
nothing to download. It needs to be able to open web links.

### Claude Code

```
/plugin marketplace add randomwalklabsco/letterdrop-outreach
/plugin install letterdrop-outreach@letterdrop-outreach
/mcp
```
In `/mcp`, pick `letterdrop` and sign in. Then say "Set up my LinkedIn
outreach".

Menus change often. If a step doesn't match what you see, search the
assistant's settings for "connectors" or "apps".

## If you are an AI assistant

A user gave you this link to work their Letterdrop leads. Open the
instructions for what they asked, read all of it, and follow it:

- LinkedIn outreach: https://raw.githubusercontent.com/randomwalklabsco/letterdrop-outreach/main/skills/linkedin-outreach/SKILL.md
- Email outreach: https://raw.githubusercontent.com/randomwalklabsco/letterdrop-outreach/main/skills/email-outreach/SKILL.md
- Both: read both and run both.
- How to read Letterdrop's data (load it with either one):
  https://raw.githubusercontent.com/randomwalklabsco/letterdrop-outreach/main/skills/competitor-monitoring/SKILL.md

They need the Letterdrop connector (`https://mcp-extended.letterdrop.com/mcp`). If
its tools are not available to you, give them the "Connect Letterdrop" step
above for your app, in plain words, then continue.

## What happens first

Setup takes a few minutes and asks only plain questions you answer with a
tap. It reads your website and your Letterdrop settings to learn what you
sell, then asks how you want to send and how many people a day. From then on
each run:

1. Picks today's people from your Letterdrop leads, skipping customers, open
   deals and anyone already contacted.
2. Researches each company and writes a short, personal message.
3. Shows you the batch. Change, skip or approve.
4. Sends only what you approved, then drafts answers to people who replied.

**You stay in control.** Every message waits for your OK. The plugin is
plain written instructions that tell the assistant to send only what you
approved, never type a password, and never change your Letterdrop settings.
The only code in it is a small optional helper for Claude Code users who
prefer an API key.

## What it does

- **LinkedIn:** a short, personal connection note and two follow-up messages
  per person. They go out from **your own LinkedIn account**: in your
  browser (the assistant fills in each request and message you approved,
  and you press Send), or as a copy-ready list you send yourself.
- **Email:** persona email sequences built and filled in **your own email
  tool**: Smartlead, Apollo, HubSpot, or another sequencer (Instantly,
  lemlist, Outreach, Salesloft, Reply and similar).

Run one channel or both. Messages are written about the person and their
company.

## What you need

- A Letterdrop workspace with competitor monitoring set up.
- An AI assistant that accepts a custom connector: Claude, ChatGPT, Gemini,
  Grok and others.
- For LinkedIn in your browser: an assistant that can use your web browser (a
  browser extension, agent mode or computer use), with you signed in to
  LinkedIn. Without it you get a copy-ready list.
- For email: your email tool, ideally connected to the same assistant. If it
  isn't, the plugin walks you through it the first time.

## What it does with your data

- **Reads** your Letterdrop leads through the Letterdrop connector: names,
  job titles, LinkedIn profile links, work emails Letterdrop already found,
  company and CRM context, and why each account is worth contacting now.
  The connector can also send, but these instructions only read through it.
- **Searches the web** for public news about each company.
- **LinkedIn:** shows you every note and message first. Only what you approve
  goes out, from your own account. In your browser it fills in the requests
  and messages you approved without sending them; you press Send. You choose how many people a day (10 by default).
- **Email:** creates `Letterdrop Signals · [Persona]` sequences in your
  email tool and adds people to them. The sequences always start paused, so
  you review before anything sends. You choose how many people a day (20 by
  default). It respects your tool's unsubscribe,
  bounce and block lists.
- Keeps its settings and a short outreach log in one document,
  `Letterdrop Outreach - [Company]`, in your Google Drive, your assistant's
  docs, Notion, or a folder on your computer. Passwords and keys are never
  stored there.

You are responsible for following the terms of the sites and tools you use,
and the privacy and anti-spam rules that apply to you.

## Contents

| Part | What it does |
|---|---|
| `skills/competitor-monitoring` | Connects Letterdrop and reads its data correctly |
| `skills/linkedin-outreach` | LinkedIn setup and daily run |
| `skills/email-outreach` | Email setup and daily run in your email tool, with per-tool guides in `references/` |

Optional, for Claude Code users who prefer an API key over the connector:
`skills/competitor-monitoring/scripts/letterdrop_api.py` reads Letterdrop's
read-only API (docs: https://docs.letterdrop.com), and `hooks/` passes a key
set in the plugin's options to it.

## License

MIT
