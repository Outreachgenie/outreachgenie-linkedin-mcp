# Use OutreachGenie Workspace Review with Auggie

**Documented install route. Auggie installation, OAuth, refresh and tool execution are unverified. This uses OutreachGenie's own public marketplace; inclusion in Augment's curated registry has not been established.**

Auggie's official [Plugins and Marketplaces documentation](https://docs.augmentcode.com/cli/plugins) supports Git repository marketplaces and `.claude-plugin` compatibility. OutreachGenie's [public marketplace](https://github.com/Outreachgenie/outreachgenie-linkedin-mcp/blob/main/.claude-plugin/marketplace.json) already includes the instruction-only `outreachgenie-workspace-review` plugin.

In Auggie, add the marketplace:

```sh
auggie plugin marketplace add Outreachgenie/outreachgenie-linkedin-mcp
```

Start interactive Auggie and open `/plugins`. Inspect and enable **OutreachGenie Workspace Review**. This package contains instructions and a fixed remote MCP reference; it bundles no local program, script or hook. Its review uses authorized saved-workspace reads and agent analysis with explicit coverage limits. The separate List Audit plugin includes a local helper and is a different workflow; inspect the plugin you select.

The remote service uses `https://api.outreachgenie.ai/mcp`. If Auggie presents an OAuth flow, verify the signed-in OutreachGenie account and chosen workspace before accepting it. Prefer a workspace containing only fictional test records for an initial check, and request `crm.read offline_access` for read-only persistent access where the client supports scope configuration. OutreachGenie approves or declines the requested scope set as a whole. Scope, role, membership and plan restrictions still apply; `crm.read` can expose several categories of saved records.

The AI host processes the returned information under its own terms and privacy policy. Review [OutreachGenie's privacy policy](https://www.outreachgenie.ai/privacy-policy) before connecting. OAuth access can be withdrawn through the workspace's Connected apps settings; revocation does not delete information already returned to the host.

If install, connection or expected tools fail, stop and report the error through [support](https://www.outreachgenie.ai/contact). Do not substitute a broader API key or another real workspace to force a test through. No successful Auggie session or official Augment listing is claimed by this guide.

[Open OutreachGenie and review product setup](https://www.outreachgenie.ai/linkedin-mcp?utm_source=augment&utm_medium=mcp_platform&utm_campaign=mcp_distribution).
