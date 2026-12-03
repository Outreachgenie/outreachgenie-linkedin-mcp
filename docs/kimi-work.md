# Connect OutreachGenie to Kimi Work

Kimi Work can import the [Official MCP Registry manifest](../server.json) in this
repository into a personal plugin. The plugin connects to OutreachGenie's hosted
MCP endpoint over Streamable HTTP:

```text
https://api.outreachgenie.ai/mcp
```

This setup path follows Kimi's current documentation. An authenticated Kimi Work
session has not been verified, and OutreachGenie is not currently approved in
Kimi's official plugin marketplace.

## Import the personal plugin

1. Install the latest Kimi Work desktop app. In a conversation, use `/` to invoke
   **Plugin Builder**, or choose **Custom plugin** in the plugin marketplace.
2. Give Plugin Builder this repository and ask it to import the root `server.json`
   as an MCP service:

   ```text
   Import https://github.com/Outreachgenie/outreachgenie-linkedin-mcp as a personal
   MCP plugin using its root server.json. Use the hosted endpoint
   https://api.outreachgenie.ai/mcp. I want to read my saved OutreachGenie prospect
   lists. Show me the connection details and requested permissions before I connect.
   ```

3. Review the generated plugin's name and endpoint. Kimi documents converting
   `server.json` into its native `kimi.plugin.json` format and registering the
   result in **Plugins → Personal**. Open that tab and click **+** to install it.
4. When Kimi asks to connect, complete OutreachGenie's OAuth flow. Choose the
   intended workspace and approve `crm.read` for the saved-list check. Review
   `offline_access` separately if Kimi requests persistent access for token refresh.
   If the client requires broader permissions than you intend, cancel the consent
   and contact [OutreachGenie support](https://www.outreachgenie.ai/contact).

The manifest contains no API key or access token. Account permissions are granted
during OAuth; importing a manifest does not grant workspace access.

## Check the connection with saved records

Use a workspace containing fictional test records for the first connection. Ask:

> Call `verify_runtime_auth`, then `list_prospect_lists`. Report the connected
> workspace and the saved lists I can read, using the actual tool results.

Confirm that Kimi displays successful tool results for the intended workspace.
An assistant's prose response, a successful import, or an unauthenticated HTTP 401
does not verify authenticated tool execution. Save any error message without
tokens or workspace records when reporting a connection problem.

OutreachGenie works with records already saved in its workspace. The MCP server
does not browse LinkedIn or Sales Navigator directly. Available tools depend on
the account's plan, role and granted scopes.

Review the [OutreachGenie privacy policy](https://www.outreachgenie.ai/privacy-policy)
and Kimi's data terms before connecting: the AI host can process records returned
through MCP. Remove the personal plugin and revoke its OutreachGenie connection
when access is no longer needed.

## Marketplace status

A personal plugin is available to the account that installs it. It does not place
OutreachGenie in Kimi's public marketplace. Kimi requires a created and basic-tested
personal plugin before a publisher applies for review. See Kimi's
[official publication process](https://www.kimi.com/en/help/plugins-and-skills/publish).

Sources checked on 2026-12-03:

- [Create or import a personal Kimi plugin](https://www.kimi.com/en/help/plugins-and-skills/create)
- [Publish to the official Kimi marketplace](https://www.kimi.com/en/help/plugins-and-skills/publish)

The documentation in this repository is MIT licensed. The hosted service remains
subject to the [OutreachGenie terms](https://www.outreachgenie.ai/terms).
