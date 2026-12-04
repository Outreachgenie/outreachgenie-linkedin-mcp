# LinkedIn MCP server for Claude, ChatGPT and Codex — OutreachGenie

Connect Claude, ChatGPT, Claude Code, or Codex to your LinkedIn prospecting
workspace: look up and import prospects, organize lists, build outreach flows,
and prepare campaigns from chat. Hosted and OAuth-secured, with MCP access
included on the Free plan.

```
https://api.outreachgenie.ai/mcp
```

**[Add to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=OutreachGenie&connectorUrl=https%3A%2F%2Fapi.outreachgenie.ai%2Fmcp)** · [Website](https://www.outreachgenie.ai/linkedin-mcp) · [Developer docs](https://www.outreachgenie.ai/developers)

[![Add to Kiro](https://kiro.dev/images/add-to-kiro.svg)](https://kiro.dev/launch/mcp/add?name=outreachgenie&config=%7B%22url%22%3A%22https%3A%2F%2Fapi.outreachgenie.ai%2Fmcp%22%2C%22oauthScopes%22%3A%5B%22crm.read%22%2C%22offline_access%22%5D%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

The Kiro link configures a remote OAuth connection for Kiro IDE/CLI with
`crm.read`, `offline_access` and no automatic tool approvals. Review the
[Kiro setup guide and client limitations](docs/kiro.md) before connecting.
Authenticated Kiro execution remains unverified.

## Free saved-list audit skill

A [native Claude/Cowork plugin bundle](docs/claude-plugin.md) now packages this
skill with the hosted MCP connector reference. It is available from this
repository's publisher marketplace; Anthropic directory approval and
authenticated Claude/Cowork execution remain unverified.

The marketplace also offers an [instruction-only workspace review](plugins/outreachgenie-workspace-review/README.md)
using remote MCP reads and agent analysis. It contains no local program and
does not reproduce the separate deterministic audit helper's exact checks.

[OutreachGenie list audit](skills/outreachgenie-list-audit/SKILL.md) checks saved prospect lists against a saved outreach flow. It finds missing personalization values, list metadata gaps, overlong invitation notes/messages and incomplete membership captures. It reads existing data and produces local JSON/Markdown findings; it does not create or activate a campaign.

Install the skill for Codex in your project with the tested [Skills CLI](https://skills.sh/docs/cli) version:

```bash
DISABLE_TELEMETRY=1 npx skills@1.7.2 add Outreachgenie/outreachgenie-linkedin-mcp \
  --skill outreachgenie-list-audit --agent codex --copy
```

Or download the [v0.1.0 skill ZIP](https://github.com/Outreachgenie/outreachgenie-linkedin-mcp/releases/download/list-audit-v0.1.0/outreachgenie-list-audit-0.1.0.zip). Installing the skill files does not connect an OutreachGenie account or grant MCP permissions.

The included demonstration is fictional and needs no account or credentials. From a checkout of this repository, with Python 3.10 or newer:

```bash
cd skills/outreachgenie-list-audit
python3 scripts/audit.py --input fixtures/fictional-snapshot.json --output-dir ../outreachgenie-audit-demo
```

The output directory must not exist. Read the generated report before considering any follow-up work. Complete collection or zero findings does not certify readiness to send.

For a real audit, [open an OutreachGenie workspace](https://app.outreachgenie.ai/), select existing lists and a saved flow, and connect the hosted MCP server with `crm.read` through a compatible host. See [account, host and privacy prerequisites](skills/outreachgenie-list-audit/references/setup.md) before connecting. The local script makes no network calls, but the host/model provider processes records returned through MCP.

The package uses the [Agent Skills format](https://agentskills.io/specification). Install the `skills/outreachgenie-list-audit` folder into a skill directory supported by your host. Current [Codex documentation](https://learn.chatgpt.com/docs/build-skills#where-to-save-skills) lists `~/.agents/skills` for user skills and `.agents/skills` within a repository. Keep the directory name and review an existing installation before replacing it. This is a local skill package, not a published plugin.

The offline helper and fictional fixture have been validated. One explicit native Codex CLI 0.160.0 invocation also passed on Linux with Python 3.11.8 in an isolated workspace. This verifies the fictional fixture workflow only; hosted OAuth, real-workspace capture, automatic skill selection, Claude Code and ChatGPT/Claude web execution remain unverified. See the [compatibility evidence](skills/outreachgenie-list-audit/references/setup.md#compatibility-evidence). A browser-only host without local Python cannot run the helper as written.

## How it differs from scraper-based LinkedIn MCP servers

Many open-source LinkedIn MCP servers sign in to LinkedIn with your session and
read pages on demand. This MCP server does not browse LinkedIn directly. It gives
the agent an [OutreachGenie](https://www.outreachgenie.ai) workspace with lists, notes,
flows, and campaign state. LinkedIn-side steps (invitations, messages, visits)
run later through the OutreachGenie Chrome companion in your own browser, at
the pace your workspace limits allow.

Importing Sales Navigator search results is a separate, user-initiated Chrome
companion workflow in your browser. Save the people to a workspace list first;
MCP can then work with those saved records. The MCP server does not browse Sales
Navigator or extract its search results. See the [Sales Navigator import and CSV
export guide](https://www.outreachgenie.ai/blog/export-sales-navigator-leads-to-csv)
for the browser steps, import limits and separate Sales Navigator subscription.

## Setup

Prefer OAuth when your host supports hosted MCP authorization. For the saved-list audit, grant only `crm.read`; it needs no write or activation scopes. The API-key examples below are fallback configuration and may grant broader access. A skill's read-tool instructions do not reduce an API key's server permissions.

### Claude (web and desktop) and ChatGPT — OAuth

1. Click **Add to Claude** above, or go to Settings → Connectors → Add custom connector and paste the server URL.
2. Sign in to OutreachGenie, choose a workspace, and approve only the scopes you want.
3. Ask: _"Verify my OutreachGenie workspace and tell me which tools you can use."_

In ChatGPT, add the same URL as a connector where your plan allows custom connectors.

### Claude Code — API key

Create a key in OutreachGenie under Settings → API keys, store it in `LINKEDIN_CRM_API_KEY`, then:

```bash
claude mcp add --transport http linkedin-crm \
  https://api.outreachgenie.ai/mcp \
  --header "Authorization: Bearer $LINKEDIN_CRM_API_KEY"
```

### Codex — OAuth

Prefer a scoped OAuth connection:

```bash
codex mcp add outreachgenie --url https://api.outreachgenie.ai/mcp
codex mcp login outreachgenie --scopes crm.read,offline_access
```

Choose the intended workspace during browser authorization. These arguments were
checked with the installed Codex CLI help on 2026-12-03; a complete authenticated
hosted workflow remains unverified. Revoke the connection in OutreachGenie when
it is no longer needed. The following legacy key configuration can grant broader
access; use it only when OAuth is unavailable:

```toml
[mcp_servers.linkedin-crm]
url = "https://api.outreachgenie.ai/mcp"
bearer_token_env_var = "LINKEDIN_CRM_API_KEY"
```

### Auggie — publisher marketplace

Use the [Auggie setup guide](docs/auggie.md) to add this repository's marketplace
and inspect the instruction-only Workspace Review plugin. Auggie installation,
OAuth, refresh and tool execution remain unverified; curated Augment registry
inclusion has not been established.

### Kimi Work — personal plugin import

Kimi documents importing this repository's root `server.json` through Plugin
Builder, then installing the converted plugin from **Plugins → Personal**. See
the [Kimi Work setup guide](docs/kimi-work.md) for OAuth review and a saved-list
connection check. Authenticated Kimi Work execution remains unverified; personal
installation does not establish official marketplace approval.

### Qwen Code — Gemini extension installation

Qwen documents installing Gemini CLI extensions from this repository. See the
[Qwen Code setup guide](docs/qwen-code.md) for project installation, OAuth
review, callback requirements and a saved-list prompt. Authenticated Qwen
execution and marketplace inclusion remain unverified.

### Kiro IDE and CLI — remote OAuth

Use **Add to Kiro** above or copy the [remote configuration](docs/kiro-mcp.json)
into the appropriate MCP settings. The [Kiro guide](docs/kiro.md) covers browser
authorization, workspace/scope review and a read-only saved-list check.
This setup does not establish Kiro Registry approval or authenticated
compatibility. Kiro Web/Mobile need a separate supported connection route.

### Gemini CLI extension — read access

Gemini CLI requires supported enterprise or paid API access. Google moved consumer
users to Antigravity CLI in June 2026; see the [official transition notice](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/).


Install the official extension from this public repository:

```bash
gemini extensions install https://github.com/Outreachgenie/outreachgenie-linkedin-mcp
```

Review the extension configuration when Gemini CLI asks to install it. In a
Gemini CLI session, run `/mcp auth outreachgenie` if authorization is needed.
Sign in to OutreachGenie, choose a workspace and grant `crm.read`; the extension
also requests `offline_access` for token refresh. It allows only saved-list,
prospect lookup, workspace and flow reads. It does not expose write or activation
tools. You can revoke the connection in OutreachGenie's workspace settings.

The extension uses Streamable HTTP with OAuth discovery and dynamic client
registration. A local browser must be able to complete the loopback callback.
The manifest was checked against the current Gemini CLI configuration interface
and OutreachGenie's public OAuth discovery. An authenticated Gemini CLI workflow
has not yet been verified; report connection failures through
[OutreachGenie support](https://www.outreachgenie.ai/contact).

[Gemini CLI extension installation and release documentation](https://geminicli.com/docs/extensions/)
describes installation, updates and removal. This is a Gemini CLI integration;
it does not imply availability in the consumer Gemini app.

### Cline — remote OAuth

In Cline, open MCP Servers → Remote Servers, enter the hosted endpoint above and
choose **Streamable HTTP**. Use the OAuth authorization flow to select a workspace
and read scope, then verify the workspace and inspect a saved list. CLI users can
use the `cline mcp` wizard and its Authorize OAuth option. Keep tool approvals
enabled. See [Cline's current MCP documentation](https://docs.cline.bot/mcp/mcp-overview).

[Our Cline Marketplace submission](https://github.com/cline/marketplace/pull/613)
is awaiting review; it is not an approved listing or a verified authenticated
Cline flow.

### VS Code / GitHub Copilot — custom connection

With Copilot selected, run **MCP: Add Server** from the Command Palette. Choose
HTTP, enter the endpoint above and give it a unique server name. Select the
personal or workspace configuration destination offered by your harness. Follow
the browser OAuth flow and review workspace/scopes before granting access.

Ask for a saved-list review and expand the actual tool result to confirm the
workspace. An AI answer without a tool call does not verify installation.
[Microsoft's setup guide](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
describes current harness and organization restrictions. Authenticated Copilot
execution remains unverified. Custom setup does not establish inclusion in the
curated GitHub MCP Registry.

## Directory and health information

The existing [Glama connector listing](https://glama.ai/mcp/connectors/ai.outreachgenie/workspace)
links to the same OAuth-protected endpoint. Its health monitor requires a
separate authenticated test profile; an unauthenticated 401 alone is expected
and does not establish successful account linking or tool execution.

## Available tools

The table below gives examples. Ask the connected client for its current tool inventory and granted scopes; available tools can change. Saved-list audits additionally use `get_workspace_context`, `get_prospect_list` and `list_prospects_in_list`, all within `crm.read`.

| Area      | Tools                                                                                                                                        | Scope                                   |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| Workspace | `verify_runtime_auth`                                                                                                                        | `crm.read`                              |
| Prospects | `lookup_prospect_by_linkedin_url`, `import_prospect`, `batch_import_prospects_to_list`, `update_prospect_note`, `add_prospect_to_list`       | `crm.read`, `crm.write`                 |
| Lists     | `list_prospect_lists`, `create_prospect_list`                                                                                                | `crm.read`, `crm.write`                 |
| Flows     | `list_flows`, `get_flow`, `create_flow`, `list_flow_template_fields`                                                                         | `crm.read`, `crm.write`                 |
| Campaigns | `create_campaign_draft`, `create_runtime_campaign`, `activate_campaign`                                                                      | `campaigns.write`, `campaigns.activate` |
| Content   | `create_content_draft`, `get_content_draft`, `update_content_draft`, `list_content_drafts`, `list_content_calendar`, `get_content_analytics` | `content.*`                             |

Leave `campaigns.activate` out if you want the agent to prepare campaigns but never start them.

## Example prompts

- "Create a list called Conference leads, import these LinkedIn profile URLs, and tell me which records were created or already existed."
- "Look up this LinkedIn profile URL and summarize what we already know before I write to them."
- "Use the Partner outreach flow with the Partner leads list. Summarize the launch plan and wait for my approval before creating the campaign."

## Limits and policy

MCP access has no separate API or MCP charge. Free includes 80 outreach actions
per week and 500 new prospects per week from LinkedIn search, Sales Navigator
and post engagement. Pro costs $15/month or $150/year (USD) and removes those
weekly product quotas. LinkedIn's own restrictions and workspace execution
controls still apply. See [current pricing and plan allowances](https://www.outreachgenie.ai/pricing)
for the full breakdown.

LinkedIn says third-party software that automates activity on its website is
not allowed, and accounts may be restricted. An AI client doesn't change that.
Keep batches small enough to review and stop on any warning.
OutreachGenie is independent and not affiliated with LinkedIn.

## License

Documentation and the audit skill in this repository are MIT licensed. The hosted service is
governed by the [OutreachGenie terms](https://www.outreachgenie.ai/terms).

## Privacy and support

Review the [OutreachGenie privacy policy](https://www.outreachgenie.ai/privacy-policy)
and your AI host's data terms before connecting. The host/model provider can
process workspace records returned by MCP. Use a fictional-data workspace for
installation tests, and disconnect access in OutreachGenie when it is no longer
needed. For connection issues, contact [OutreachGenie support](https://www.outreachgenie.ai/contact).
Never include credentials or customer records in public issues.

### Google Antigravity App, CLI and IDE

Native plugin configuration and a fixed read-tool allowlist are included. See
[the setup and permission limits](docs/antigravity.md). Custom installation does
not establish partner Marketplace approval or authenticated compatibility.
