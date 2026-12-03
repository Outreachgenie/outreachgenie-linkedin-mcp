# OutreachGenie in Qwen Code

Qwen Code [documents support for Gemini CLI extensions](https://qwenlm.github.io/qwen-code-docs/en/users/extension/introduction/), including installation directly from a public Git repository. This repository already contains a Gemini extension manifest for the hosted OutreachGenie MCP server. A separate native implementation is not required for that documented installation route.

This is a custom setup guide. Qwen installation, OAuth and authenticated tool execution have not been tested here, and no Qwen marketplace listing is claimed.

## Install in a project

Review the root `gemini-extension.json`, then run in the project where you want the connection enabled:

```bash
qwen extensions install https://github.com/Outreachgenie/outreachgenie-linkedin-mcp --scope project
```

Start Qwen Code and use `/extensions` and `/mcp` to inspect the installed extension, endpoint and authentication state. Qwen documents conversion from `gemini-extension.json` and support for `httpUrl`, OAuth and `includeTools`; verify the resulting configuration before granting access.

The manifest uses `https://api.outreachgenie.ai/mcp`, requests `crm.read` and `offline_access`, and includes saved-workspace read tools. The local tool filter does not narrow an OAuth grant by itself. OutreachGenie approves or declines the complete scope set requested by the client; decline an unexpected write or activation grant.

Follow the browser authorization flow and choose the intended OutreachGenie workspace. Qwen's default OAuth callback is local to the machine running Qwen, so a cloud terminal needs a correctly configured callback route. Follow [Qwen's MCP/OAuth documentation](https://qwenlm.github.io/qwen-code-docs/en/users/features/mcp/) for that setup and token storage: its default token file is plaintext with mode 0600; encrypted storage is an opt-in option where supported.

## Verify a saved-list read

Ask:

> Verify my OutreachGenie workspace and show my saved prospect lists. Ask which list to inspect. Do not change records or activate a campaign.

Inspect the actual tool result and workspace name. An answer without a successful tool call does not establish installation. If authentication or the call fails, keep that result as unverified rather than treating the setup instructions as a successful test.

MCP access is available on Free, Pro and Agency; tool-specific plan, role and scope limits apply. This connects to saved OutreachGenie records and does not expose a direct LinkedIn API. See [account and permission details](https://www.outreachgenie.ai/linkedin-mcp?utm_source=qwen-code&utm_medium=mcp_platform&utm_campaign=mcp_distribution).

To remove the extension, use `qwen extensions uninstall outreachgenie` and review its scope in the extension manager. Revoke the OAuth connection in OutreachGenie when it is no longer needed; uninstalling local files alone is not evidence of token revocation.
