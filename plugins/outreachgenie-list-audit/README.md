# OutreachGenie List Audit for Claude

Review selected saved prospect lists against an existing outreach flow. The
bundled skill collects authorized saved records through OutreachGenie's hosted
MCP connector and uses a Python helper to find missing template values, text
limits and incomplete captures. It produces local JSON and Markdown reports.
It does not create or activate a campaign, send a message or execute a LinkedIn
action. OutreachGenie is independent of LinkedIn.

## Install from OutreachGenie's public marketplace

In Claude Code, review and add this repository's marketplace, then install the
plugin:

```bash
claude plugin marketplace add Outreachgenie/outreachgenie-linkedin-mcp
claude plugin install outreachgenie-list-audit@outreachgenie
```

For chat and Cowork, Claude documents adding a GitHub marketplace through
**Plugins > Add > Add marketplace**, or uploading a ZIP of this plugin folder
through **Add > Upload plugin**. See the current
[plugin installation and testing instructions](https://claude.com/docs/plugins/build).
This repository is the publisher's own marketplace. Publication here does not
mean that Anthropic has listed, reviewed or approved this plugin.

For a local checkout, validate the plugin before loading it:

```bash
claude plugin validate plugins/outreachgenie-list-audit --strict --profile directory
claude --plugin-dir ./plugins/outreachgenie-list-audit
```

## Connect the workspace separately

The bundled `.mcp.json` references `https://api.outreachgenie.ai/mcp` without
credentials. In chat and Cowork, open the installed plugin's page and add or
connect its OutreachGenie connector. Claude Code loads the remote reference
directly; use `/mcp` to inspect its state and authorize when needed. On Team or
Enterprise, organization administration may be required to add the connector.

Sign in through OutreachGenie's browser OAuth flow, choose the intended
workspace and inspect the complete requested permissions. The audit needs
`crm.read`; `offline_access` may be requested for token refresh. Decline an
unexpected broader grant. This plugin does not configure OAuth scopes,
restrict the server's tool inventory or reduce permissions on an existing
connection. Its read-tool instructions are workflow guidance, not an access
control. Keep the host's tool approval prompts enabled.

Real audits require an OutreachGenie account, accessible saved lists and a
saved flow, plus a host that can store a private snapshot and run Python
3.10 or later. A browser-only session may not supply that execution environment.
Product plan, role and scope limits still apply. Start with the
[OutreachGenie setup page](https://www.outreachgenie.ai/linkedin-mcp?utm_source=claude&utm_medium=mcp_platform&utm_campaign=mcp_distribution)
if you need an account or connection guidance.

## Example prompts and fictional demo

- "Run the bundled fictional saved-list audit and explain its findings. Do not connect a real workspace."
- "Audit my selected saved prospect list against this saved flow for missing personalization values. Use read tools and show capture limits."
- "Review this existing audit snapshot for text-length and membership-coverage findings. Do not change records or start a campaign."

The first prompt uses only fictional data. The other two describe intended
workflows; they have not been verified in authenticated Claude or Cowork
sessions. Use a fictional-data workspace for first connection tests. Resolve
workspace, list and flow IDs before collecting records.

From this plugin's `skills/outreachgenie-list-audit` directory, the fictional
helper can also run directly:

```bash
python3 scripts/audit.py --input fixtures/fictional-snapshot.json --output-dir /private/path/new-demo-report
```

Choose a new private output directory that does not exist. The helper uses the
Python standard library and makes no network calls. Review the generated report;
zero findings do not establish send readiness, permission to contact, field
truth or LinkedIn compliance.

## Validation and remaining limits

This native bundle reuses the existing saved-list audit skill as regular files.
The packaged helper's 26 offline checks pass. Claude Code 2.1.319 strict
manifest/MCP and local directory-profile checks pass with no findings. A local
marketplace install in an isolated configuration directory succeeded and
reported one skill and one remote MCP reference. That verifies package
installation and inventory only. Chat/Cowork installation, authenticated
execution on every surface, automatic skill selection, OAuth callback and
token refresh remain unverified. The developer
portal's full validation, security scan and directory review have not run.

The connector and plugin bundle require separate directory submissions by the
same intended publisher organization. A self-hosted marketplace does not submit
either of them. See Anthropic's current
[publishing instructions](https://claude.com/docs/directory/publish).

## Privacy, support and license

The AI host/model provider processes records returned through MCP. Keep snapshots
and reports private, collect only the selected records, and never include tokens
or customer data in public issues. Review
[OutreachGenie's privacy policy](https://www.outreachgenie.ai/privacy-policy)
and your host's data terms before connecting. Disconnect workspace access in
OutreachGenie when no longer needed. Report issues through
[OutreachGenie support](https://www.outreachgenie.ai/contact).

This plugin's documentation and helper are MIT licensed; see `LICENSE`. The
hosted service is proprietary and governed by
[OutreachGenie's terms](https://www.outreachgenie.ai/terms).
