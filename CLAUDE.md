# CLAUDE.md

This repo is public. Everything in it, including commits and PRs, is visible to anyone.

## Commits and PRs
- Keep commit messages, PR titles and PR descriptions short and generic.
- No ticket IDs, customer names, workspace names or internal system names.

## What never goes in this repo
- Evals, test data, API keys or real lead data. `evals/` is gitignored for this reason.

## Writing skills
- Describe the plugin only as reading Letterdrop data through the connector and drafting messages the user approves and sends.
- Never describe internal data sources or internal services.
- Examples use made-up people and companies, never real customers or prospects.
- Messages are about the person and their company. Never name a competitor, never copy another prospect's details.

## Releasing
- Bump `version` in `.claude-plugin/plugin.json` on every skill change.
