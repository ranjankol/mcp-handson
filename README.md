# MCP Hands-On

These Python examples use the Model Context Protocol (MCP) over standard input and output (stdio). The weather and Airbnb clients launch a server subprocess, initialize a session, list the available tools, and call a tool. The local notes server exposes tools to read and append notes in a text file.

## Repository activity

| Date | Commit | What changed |
| --- | --- | --- |
| 2026-12-14 | [`781d35f`](https://github.com/ranjankol/mcp-handson/commit/781d35fbb099a30b3a1f8e704be24032e7faf598) | Added the FastMCP weather server, a Python stdio client, and the initial project configuration. |
| 2026-12-15 | [`9046b79`](https://github.com/ranjankol/mcp-handson/commit/9046b79a6b1f39de31b75fe34f6992dab4b1b882) | Added the OpenBnB Airbnb client and declared Beautiful Soup. |
| 2026-12-21 | [`0f96cea`](https://github.com/ranjankol/mcp-handson/commit/0f96cead6e7dc23bd2ed0fec7ce29db7cf63830c) | Documented the MCP examples and Airbnb integration findings. |
| 2026-12-23 | [`768b81e`](https://github.com/ranjankol/mcp-handson/commit/768b81e94bfe914c61a09aab69b6d25350e19ac5) | Added the local notes MCP server and a sample notes file. |

## Run the local weather example

From the repository root, use Python 3.12 and [uv](https://docs.astral.sh/uv/). The project requirements are in [`pyproject.toml`](pyproject.toml).

```sh
uv run client.py
```

[`client.py`](client.py) starts [`weather.py`](weather.py) and calls `get_weather` with `New York`. The server returns the fixed demo string `The Weather is Hot and Dry` for every location.

## Run the local notes server

Configure a stdio MCP client to launch `uv` with the arguments `run` and `local.py`, and set its working directory to the repository root. The equivalent shell command is shown below.

```sh
uv run local.py
```

[`local.py`](local.py) registers two tools under the server name `LocalNotes`.

| Tool | Arguments | Behavior |
| --- | --- | --- |
| `read_notes_from_file` | None | Returns the contents of [`notes.txt`](notes.txt), `No notes file found.` if it is missing, or `No notes found.` if it is empty. |
| `add_note_to_file` | `content` (string) | Appends the text followed by a newline. Creates the file if needed and returns a confirmation with its absolute path. |

Both tools use UTF-8 and look for `notes.txt` next to `local.py`. Calling the append tool in this checkout modifies the tracked sample file.

To try the tools, call `add_note_to_file` with `{"content": "Buy coffee"}`, then call `read_notes_from_file` with `{}`. The returned text includes the new note alongside any existing notes.

## How the Airbnb example works

[`client_airbnb.py`](client_airbnb.py) starts [OpenBnB's Airbnb MCP server](https://github.com/openbnb-org/mcp-server-airbnb) through `npx` and calls `airbnb_search` with `Kolkata`. The client passes its `PATH` and a public npm registry setting to the child process. The checked-in launch configuration includes a robots.txt override. Review that argument and use a configuration that respects the site's access rules before running the live example.

Use a Node.js version supported by the server and its dependencies. The repository leaves the npm package version unpinned, so a fresh install can resolve a different version. To check which Node.js, npm, and npx the client will inherit, run:

```sh
command -v node
command -v npm
command -v npx
node --version
node -p 'typeof File'
```

Check that all three commands resolve to the same Node.js installation. When a dependency requires Node's global `File` API, the last command should print `function`.

## Airbnb integration findings

| Symptom | Explanation |
| --- | --- |
| npm `ENOTFOUND`, followed by MCP `Connection closed` | If npm cannot resolve its configured registry, `npx` may exit before starting the server. The Python client then sees the stdio connection close. Check registry reachability and the subprocess output first. |
| `AttributeError: module 'mcp.os' has no attribute 'environ'` | Check which module the client is using to read environment variables. The checked-in client explicitly imports Python's standard-library `os` as `system_os` for that purpose. |
| npm `EBADENGINE` or `ReferenceError: File is not defined` | The server or a dependency may require a newer Node.js runtime. Check the dependency's engine requirement and confirm that `npx` sees the intended Node.js installation. |
| `Could not find data script element` | An MCP session can initialize and list tools successfully while a search still fails. If the provider returns a regional handoff page, the HTML may lack the embedded JSON script the server expects. |

### Why the regional domain matters

A regional handoff page directs the visitor to a different storefront. The search parser expects results HTML containing a script with the ID `data-deferred-state-0`. Where the applicable regional hostname serves the search page directly, that response can contain the data the parser needs. Checking the response type and the expected script helps distinguish a website response issue from an MCP transport issue.

A change made in the local `npx` cache is temporary and can disappear on a fresh install. For a reproducible integration, pin the server version and use a maintained configuration for the regional base URL. Test the handoff and search-page cases with synthetic HTML, then verify search, listing details, filters, and pagination with a clean install.
