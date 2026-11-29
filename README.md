# Your own GroupMe MCP server

Run your own copy of [groupme-mcp-server](https://github.com/oddrationale/groupme-mcp-server)
on [FastMCP Gateway](https://horizon.prefect.io) (formerly Prefect Horizon), so
Claude, Cursor and other MCP clients can read, search and send
GroupMe messages as you, from anywhere. The Gateway's free personal tier is
enough, and the copy keeps itself up to date.

> **Just want it on your own computer?** You don't need this template. Run
> `uvx groupme-mcp-server` from your MCP client instead; see
> [Run it locally](https://github.com/oddrationale/groupme-mcp-server#2a-run-it-on-your-computer).

## Set it up (about 5 minutes)

1. **Create your copy.** Click **Use this template → Create a new repository**
   at the top of this page. Private is fine.
2. **Get your GroupMe token.** Sign in at <https://dev.groupme.com>, click
   **Access Token** in the top right, and copy it. Treat it like a password:
   anyone who has it can read and send messages as you.
3. **Deploy it.** Sign in at <https://horizon.prefect.io> with GitHub, connect
   your GitHub account, and pick the repository you just created. Then:
   - **Entrypoint:** `server.py:mcp`
   - **Authentication:** **on**. With it off, anyone who finds the URL can
     use your GroupMe account.
   - **Environment variables:** add `GROUPME_ACCESS_TOKEN` with the token from
     step 2.

   Click **Deploy Server**. Your server's URL looks like
   `https://<your-server-name>.fastmcp.app/mcp`.
4. **Connect your client.** Add that URL to your MCP client as a remote
   (HTTP) server. The Gateway shows ready-made snippets for Claude, Cursor and
   others, and you'll sign in once in the browser.

Try it: ask your assistant *"What's new in my GroupMe chats?"*

## Staying up to date

Nothing to do. The **Update** workflow runs every day:

1. It moves `uv.lock` to the newest groupme-mcp-server release and the newest
   compatible dependencies. Other packages must have been published for 3
   days first, so a broken release has time to be withdrawn.
2. It checks the server still installs and loads, exactly as the Gateway
   builds it.
3. It pushes the update to `main`, and the Gateway redeploys.

If a step fails, nothing is pushed, your server keeps running the last good
version, and GitHub emails you about the failed run. Run it by hand any time
from **Actions → Update → Run workflow**.

Once a month Dependabot may open a pull request that bumps the workflows' own
GitHub Actions. Merging it is optional.

Things that can stop updates:

- **Branch protection on `main`** that blocks the workflow's push. Leave
  `main` unprotected, or allow GitHub Actions to push to it.
- **Inactivity.** GitHub turns off scheduled workflows in a public
  repository after 60 days with no commits. Daily updates normally prevent
  that; if it happens, re-enable **Update** under **Actions**.
- **"Deploy only after CI passes"** in the Gateway. Pushes made by the
  workflow don't start the Check workflow, so leave that setting off.

## Configuration

`GROUPME_ACCESS_TOKEN` is the only required setting. Everything else, such as
log level and OpenTelemetry tracing, is optional; see
[Configuration](https://github.com/oddrationale/groupme-mcp-server#configuration).

To stay on one version, set an exact pin in `pyproject.toml`
(`"groupme-mcp-server==0.4.0"`), run the same `uv lock` command as
`.github/workflows/update.yml`, and commit both files. The Update workflow
then keeps that version and only updates its dependencies.

## Security

- **This server is you.** Everyone who can connect acts as your GroupMe
  account: they can read all your chats and post as you. Keep the Gateway's
  authentication on, and only add people to your Gateway organization if you
  want them to have that access.
- **Your token stays on the server.** Clients never see it; it goes only to
  GroupMe.
- **The Gateway sees your traffic.** Messages read or sent through it pass
  through Prefect's infrastructure. Run the server locally if that isn't
  acceptable.

## License

[MIT](LICENSE)
