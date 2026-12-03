# OutreachGenie for Google Antigravity

This repository contains a native Antigravity plugin for the App, CLI and IDE. It
bundles the hosted MCP connection, nine read tools and the saved-list audit skill.
The public plugin metadata and scripts are MIT licensed; the hosted OutreachGenie
service is proprietary and has its own terms. OutreachGenie is independent of LinkedIn.

## Install

With the current Antigravity CLI installed, review this repository and run:

```bash
agy plugin install https://github.com/Outreachgenie/outreachgenie-linkedin-mcp
agy plugin list --json
```

The manifest is `.antigravity-plugin/plugin.json`; the hosted server and tool
allowlist are in `mcp_config.json`. Antigravity names the connection
`outreachgenie_workspace`. A custom installation does not mean this plugin is
approved in the partner Marketplace.

## Connect and check permissions

Open `/mcp`, connect the OutreachGenie server and follow the browser OAuth flow.
Sign in to OutreachGenie and choose the workspace you intend to share. The server
supports client registration and metadata discovery; no workspace key is embedded.

The nine-tool allowlist limits tools exposed to the model. It does **not** reduce
Antigravity's OAuth scope request. Review the actual requested scope set before
authorizing and decline if it is broader than you need. OutreachGenie approves or
declines the complete requested set; its consent screen has no individual scope
switches. `crm.read` is sufficient for the saved-data reads here; `offline_access`
enables refresh when a client requests it.

Start by asking the agent to verify the connected workspace and list saved
prospect lists. Confirm the workspace before returning records in a conversation.
The plugin does not expose campaign activation or write tools. The audit skill
can inspect its bundled fictional snapshot without an OutreachGenie account;
connected workspace data still requires authorization.

## Validation status

The official Antigravity CLI 1.5.23 strict validator reports no findings. A local
install discovered one MCP server and the saved-list audit skill; uninstall
restored the previous plugin inventory. These checks establish package loading,
not OAuth or tool-execution health.
Authenticated execution in the App, CLI, IDE and Remote Agents is unverified.
No review cases or demo recording are claimed completed. If authorization or a
tool fails, report the actual error through https://www.outreachgenie.ai/contact .
Revoke a connection in OutreachGenie's workspace settings when no longer needed.

## Official references

- [Google's Gemini CLI consumer transition](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)
- [Antigravity plugin installation](https://antigravity.google/docs/plugins)
- [Native package and Marketplace requirements](https://antigravity.google/docs/build-plugins)
- [MCP and OAuth configuration](https://antigravity.google/docs/mcp)
