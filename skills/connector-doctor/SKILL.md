---
name: connector-doctor
description: Diagnose and fix broken app connections (MCP servers, Composio, Zapier, OAuth apps, CLI logins) — expired sign-ins, the wrong account, missing scopes, servers that won't start. Always confirms which account a connector acts as before any write. Use on 401/403/404 from a connector, "not connected", or before first use of a connector for writes.
---

# Connector doctor

## Triage (in order, stop at the first that explains it)
1. **Is it connected at all?** List the connections/servers. States like failed, not_started, retrying, "command not found" mean the server never ran: report its own error text and the fix (install the command, restart the app, add the folder).
2. **Who is it signed in as?** Call the connector's whoami / get-authenticated-user. Compare with the account the task needs (owner, workspace, org). **Different account → stop.** Do not write with the wrong identity, even if it would succeed.
3. **Is the sign-in alive?** 401, "bad credentials", "token expired" → the human must reconnect. Generate the reconnect link if the platform offers one; never ask for passwords or tokens in chat.
4. **Is the scope enough?** 403, "resource not accessible", "insufficient scope" → name the missing permission (for example repo creation, write access to one repo) and ask for that grant only.
5. **Is the target right?** 404 can mean "does not exist" or "no access". Check with a read call on something you know exists.
6. **Is it the service?** 5xx or timeouts on every call → check the service's status page; retry later instead of reconnecting.

## Fallback ladder
Connector broken and the human is away → use another route that acts as the **same** person with the **same** limits: another connector for the same app, the official CLI already signed in on their machine, or a browser session they are signed in to. Never use someone else's account or saved credentials. If no equivalent route exists, park the step and keep going with the rest.

## Health file
`stack/connectors.md`: connector | account it acts as | scopes | last verified | known issues. Update it whenever you verify or fix one.

## Report
`<connector>: <state>. Acts as: <account>. Problem: <one line>. Fix: <one action the human takes, with link>.`
