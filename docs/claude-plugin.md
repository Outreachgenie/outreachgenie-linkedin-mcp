# OutreachGenie plugin for Claude and Cowork

Two bundles are available from this repository's publisher marketplace:

| Package | Workflow |
| --- | --- |
| [OutreachGenie Workspace Review](../plugins/outreachgenie-workspace-review/README.md) | Remote MCP reads and bounded agent analysis; no program or local file workflow. This variant was added because the directory's current check restricts bundled scripts to Verified publisher organizations. Portal acceptance and live execution remain separate checks. |
| [OutreachGenie List Audit](../plugins/outreachgenie-list-audit/README.md) | Existing skill plus a local Python audit helper. This keeps the deterministic offline workflow available through the publisher marketplace; it currently cannot pass directory validation for an unverified publisher organization. |

For the instruction-only variant, use `claude plugin install
outreachgenie-workspace-review@outreachgenie` after adding the marketplace.
It does not download or invoke the separate Python helper. Its conclusions rely
on successful MCP reads and agent analysis, with stated collection limits.
Both variants keep authenticated host execution unverified.

The [native plugin bundle](../plugins/outreachgenie-list-audit/README.md) packages
the existing saved-list audit skill and an OAuth reference to OutreachGenie's
hosted MCP endpoint. It uses the folder format documented for Claude chat,
Cowork and Claude Code. Isolated local Claude Code installation and component
inventory have been verified. Chat/Cowork installation and all authenticated
execution remain unverified.

The repository also supplies a publisher marketplace at
`.claude-plugin/marketplace.json`. Claude Code users can review and add it with:

```bash
claude plugin marketplace add Outreachgenie/outreachgenie-linkedin-mcp
claude plugin install outreachgenie-list-audit@outreachgenie
```

Chat and Cowork users can follow Claude's
[GitHub marketplace or ZIP upload instructions](https://claude.com/docs/plugins/build).
Connect OutreachGenie from the installed plugin's Connectors section and inspect
the complete OAuth consent request. The audit uses read tools; the package does
not enforce a limited server inventory or reduce permissions on an existing
connection.

This is publication in OutreachGenie's own repository/marketplace, not an
Anthropic directory submission or approval. Anthropic's current
[directory process](https://claude.com/docs/directory/publish) calls for separate
MCP connector and plugin-bundle submissions. The bundle source path for that
process is `plugins/outreachgenie-list-audit`.

## Keeping the package current

The canonical skill remains `skills/outreachgenie-list-audit` at the repository
root. After changing it, update the regular-file copies and validate:

```bash
python3 scripts/sync_claude_plugin.py
python3 scripts/sync_claude_plugin.py --check
claude plugin validate plugins/outreachgenie-list-audit --strict --profile directory
claude plugin validate . --strict
```

No symlink or reference outside the plugin folder is needed at installation.
The helper has no dependencies beyond Python 3.10+. Local validation cannot
replace the portal checks, security review, reviewer test account or real
hosted OAuth/tool testing.
