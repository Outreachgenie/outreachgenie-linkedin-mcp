# OutreachGenie MCP for Kiro IDE and CLI

Connect Kiro to saved prospects, lists and outreach flows in an authorized
OutreachGenie workspace. This configuration requests `crm.read` and
`offline_access` for token refresh. It leaves tool approval prompts enabled.

[![Add to Kiro](https://kiro.dev/images/add-to-kiro.svg)](https://kiro.dev/launch/mcp/add?name=outreachgenie&config=%7B%22url%22%3A%22https%3A%2F%2Fapi.outreachgenie.ai%2Fmcp%22%2C%22oauthScopes%22%3A%5B%22crm.read%22%2C%22offline_access%22%5D%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

The button follows Kiro's official [install-link schema](https://kiro.dev/docs/mcp/share/).
Review the configuration Kiro presents before installing it.

## Manual setup

Merge [kiro-mcp.json](kiro-mcp.json) into the appropriate MCP configuration,
preserving your other servers. In the IDE, use the MCP panel or command palette
to open workspace `.kiro/settings/mcp.json` or user
`~/.kiro/settings/mcp.json`. Kiro CLI also reads the user-level file. Refer to
Kiro's current [MCP configuration guide](https://kiro.dev/docs/mcp/configuration/)
for surface-specific configuration locations.

```json
{
  "mcpServers": {
    "outreachgenie": {
      "url": "https://api.outreachgenie.ai/mcp",
      "oauthScopes": ["crm.read", "offline_access"],
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

The hosted service supports OAuth discovery and Dynamic Client Registration.
This configuration supplies no API key, client secret or fixed client ID. Kiro
should open a browser when authorization is required. Sign into OutreachGenie,
choose the intended workspace and inspect the complete consent request. For
this read workflow, proceed only when it requests `crm.read` and
`offline_access`. Decline an unexpected broader request; tool approval prompts
do not reduce OAuth permissions.

For an account or product setup instructions, see the
[OutreachGenie setup page](https://www.outreachgenie.ai/linkedin-mcp?utm_source=kiro&utm_medium=mcp_directory&utm_campaign=mcp_distribution).
Product plan, role and granted-scope limits still apply.

## Verify the connection

Use a workspace containing only fictional test records for the first check.
Ask Kiro: "Verify my OutreachGenie workspace and list the saved prospect lists.
Show the actual tool results and do not change any records."

Inspect the returned workspace and the tool result. A model answer without an
MCP call does not verify the connection. Do not grant write or campaign
activation scopes for this test. Disconnect the integration in OutreachGenie
when access is no longer needed.

## Compatibility and limits

The configuration and badge were checked against official Kiro documentation
on 3 December 2026. The badge's decoded config matches the downloadable JSON.
Kiro installation, OAuth callback, token refresh and authenticated tool
execution have not been tested. This documentation is a setup route, not
confirmation of a Kiro Registry listing or approval.

Kiro's documentation supports browser OAuth for user-configured remote MCP
servers in IDE and CLI. It says Kiro Web and Mobile do not use these OAuth
settings; those surfaces need headers or a compatible OAuth Power. This guide
does not establish Web/Mobile support. If authorization fails, check current
Kiro OAuth and callback guidance before retrying; do not paste a secret into
the install link or commit tokens to a configuration file.

## Privacy, support and license

MCP returns authorized workspace records to your AI host/model provider. Review
its data terms and [OutreachGenie's privacy policy](https://www.outreachgenie.ai/privacy-policy)
before connecting. Report connection issues to
[OutreachGenie support](https://www.outreachgenie.ai/contact), without credentials
or customer data in public issues. This repository's documentation is
[MIT licensed](../LICENSE); the hosted service is proprietary and governed by
[OutreachGenie's terms](https://www.outreachgenie.ai/terms). OutreachGenie is
independent of LinkedIn.
