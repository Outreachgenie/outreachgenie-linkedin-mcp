# OutreachGenie Workspace Review

Review selected prospect lists and a saved outreach flow using authorized
OutreachGenie MCP reads and agent analysis. The skill guides Claude through
scope selection, saved-field checks and a bounded report of concrete issues
and incomplete coverage. It does not modify records, prepare or activate a
campaign, send a message or browse LinkedIn. OutreachGenie is independent of
LinkedIn.

This instruction-only bundle includes a skill, a reference to the hosted
MCP endpoint, public documentation, a license and an icon. It contains no local
programs, hooks or agents, and it does not fetch or run a helper elsewhere.
The separate saved-list audit helper remains available outside this bundle;
its deterministic automation is not part of this review workflow. Agent
analysis can miss findings and does not reproduce that helper's exact checks.

## Connect the workspace

Review this repository, then add its publisher marketplace and install the
instruction-only review package in Claude Code:

```bash
claude plugin marketplace add Outreachgenie/outreachgenie-linkedin-mcp
claude plugin install outreachgenie-workspace-review@outreachgenie
```

In chat and Cowork, use the supported GitHub marketplace or plugin ZIP upload
route described in [Claude's plugin guide](https://claude.com/docs/plugins/build).
This publisher marketplace is separate from Anthropic's directory; publication
here does not mean Anthropic has reviewed or approved the package.

In chat and Cowork,
open the installed plugin's Connectors section and connect OutreachGenie.
Claude Code loads the included HTTP MCP reference; inspect `/mcp` for its
connection state. Organization administration may be required on a team plan.

The fixed endpoint is `https://api.outreachgenie.ai/mcp`. Sign in through the
browser OAuth flow, select the intended workspace and inspect the full consent
request. This review needs `crm.read`; `offline_access` may enable refresh.
Decline an unexpected broader request. This package does not configure scopes,
restrict the server inventory, reduce an existing grant or automatically approve
tool calls. The skill's read-tool guidance is not an access control.

An OutreachGenie account, accessible selected saved lists and a saved flow are
required. Use only fictional records for first connection tests. Available
tools depend on plan, role and granted scopes. If a required tool is absent,
the skill must report the gap rather than invent results or request write
access. The workflow reads up to 100 selected memberships and labels partial
or unknown coverage.

## Example prompts

- "Verify my selected OutreachGenie workspace and list its saved prospect lists. Show the actual read-tool results."
- "Review this saved prospect list against my selected saved flow for missing personalization values. Do not change anything."
- "Explain the confirmed findings and collection gaps from the selected records. Do not treat zero findings as permission to send."

These are intended workflows. Authenticated Claude, Cowork and Claude Code
execution has not been verified. A successful package validation or install
does not verify live MCP execution, OAuth, token refresh or automatic skill
selection. No directory approval is claimed.

## Privacy, support and license

Only read the selected authorized workspace records. The AI host/model provider
can process records returned by MCP; review its data terms and
[OutreachGenie's privacy policy](https://www.outreachgenie.ai/privacy-policy)
before connecting. Keep customer details out of public issues and revoke the
connection in OutreachGenie when access is no longer needed. Contact
[OutreachGenie support](https://www.outreachgenie.ai/contact) for connection
issues. [Setup information](https://www.outreachgenie.ai/linkedin-mcp?utm_source=claude&utm_medium=mcp_platform&utm_campaign=mcp_distribution)
is available on the product website.

This bundle's instructions and documentation are MIT licensed. The hosted
service is proprietary and governed by
[OutreachGenie's terms](https://www.outreachgenie.ai/terms).
