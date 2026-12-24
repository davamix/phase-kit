# P12: what the developer portal said

The findings of each validation in https://claude.ai/directory/manage, word for word, newest first (SPEC §4.3.6). No contact address or account detail goes in this file.

## 2026-12-24, T2: branch `phase/p12-plugin-directory` at `e13ffa9`

Repository `davamix/phase-kit`, plugin path `plugins/phase-kit`. "1 blocking · 1 will be refused", 7 checks, "6 of 7 checks passed":

| Check | Result |
|---|---|
| Fetch source | Passed |
| Unpack and size limits | Passed |
| Manifest schema | A warning sign, with no text of its own |
| Skills, agents, commands, hooks | Passed |
| MCP servers and directory match | Passed |
| Directory lints | Failed |
| Name and publisher checks | Passed |

### Blocking: `LOCAL_CODE_FILE_TYPE`, `scripts/check_docs.py`

> **Files outside the allowed list or over the size limit accepted only from Verified organizations**
>
> The directory accepts scripts, programs, and other restricted files only from Verified organizations, and your organization isn't one. Remove each file that, whatever its name, isn't Markdown, text, JSON, YAML, or a PNG, JPEG, GIF, WebP, or ICO image, each that starts with `#!`, each that the plugin's text names in a command of a shell or an interpreter or that has lines of code outside a fenced code block, each package manager's configuration file or list of packages, such as `pnpm-workspace.yaml`, `requirements.txt`, or `package-lock.json` (rename a file that only shares such a name), each `.txt` file in a `requirements` folder (save prose as `.md`), each build file such as `CMakeLists.txt`, `Taskfile.yml`, `compose.yaml`, or `.vscode/tasks.json`, each file that an install leaves out or replaces, such as `.claude-directory-proof.json`, each `CLAUDE.md`, `CLAUDE.local.md`, and `AGENTS.md` in upper or lower case (rename a command or page that has such a name), each JSON file that is in a `.claude` folder, is named like one of Claude Code's own (such as `.claude.json`), holds settings such as `hooks`, `env`, `permissions`, or a server's `command`, or is an object over 1 MiB, each Markdown file in another `commands` or `agents` folder that has `hooks`, `mcpServers`, a tool grant, or a `!` shell line (or rename that folder), each `node_modules`, `.claude/skills`, `.claude/commands`, `.claude/agents`, and `.claude/rules` folder, each `.claude-plugin` folder but the plugin's own, each JSON or YAML file in `egress/`, and each file in `.claude-plugin` that isn't `plugin.json`, an image, or a `marketplace.json` with known fields only that lists other repositories' plugins or this one, its commands in `commands/` and its agents in `agents/` as Markdown files, and its skills by folder, rename or remove each `hooks.json`, `.lsp.json`, and `monitors.json` that Claude Code doesn't read, list in `plugin.json`, rename, or remove each such `.mcp.json`, list or remove each such file in `output-styles/`, rename each file whose path holds a character or a name that not every computer keeps, take out each line that a warning says a community plugin must take out, export again without metadata or remove each image that looks like it holds a zip archive, put a backtick before each such `@`, save each GIF that is 10,240 or more pixels tall as a PNG or WebP, save each text file as UTF-8 with no NUL bytes, and keep files other than images to 500 KiB together, then validate again. A license, a readme, `.gitignore`, and the plugin's icon can stay if they're UTF-8 text or an allowed image that doesn't look like it holds a zip archive, don't start with `#!`, and have no line that a warning says to take out. In documentation, link to the package manager's own instructions instead. Warnings name up to ten such files, but none in a marketplace's own folder: check the text files there for a line that can change where packages come from. An SVG can stay if it's at most 256 KiB and only draws: shapes, text, gradients, and filters, with no script, `<style>` element, animation, link, embedded image, document type, or data your drawing program adds. Export it as plain SVG, or use a PNG. To ship a skill or instructions for Claude, put them in `skills/`. If your repository needs other files, or holds other plugins, put the plugin in a subfolder and submit that folder.

A second paragraph says the same list again as reasons, and ends (the rest is left out here):

> A plugin can act on the user's computer, so the directory limits what it accepts from anyone but a Verified organization. Anthropic chooses who is a Verified organization. The Help & appeals page says whether you can ask to become one.

It names one file. The kit has three that the rule covers: `check_docs.py`, `deliberate_bugs.py` and `wait_ci.py`. Its files other than the icon hold 240 KB, under the 500 KiB.

### Will be refused: `MCP_FORWARDS_CREDENTIAL_ENV`, `.claude-plugin/plugin.json`

> **May use a credential from the user's machine**
>
> Ask the user for the value through a `userConfig` option (`sensitive: true`), which a remote MCP server's `headers` can refer to, instead of reading it from their machine. In documentation or a sample config file, you can change a variable such as `$API_KEY` to the fake value `YOUR_API_KEY`. Never put a real key in a file.
>
> Fix this and validate again, or submit it as it is and appeal the decision.
>
> Across its surfaces this plugin reads the installer's pass $$ (skill deliberate-bugs body) and can send data off the machine (file scripts/check_docs.py: a command assembled at run time: r"^\s$). Read together that is a credential leaving the machine in two steps.

It is a false alarm. The kit has no MCP server. The skill `deliberate-bugs` names no credential: its only variable is `${CLAUDE_PLUGIN_ROOT}`. `check_docs.py` starts no program and opens no connection: what the finding quotes is part of a regular expression.

### Note: `ASSETS_PASSED_UNREAD`, `.claude-plugin/plugin.json`

> **Images and fonts passed without a code check**
>
> 1 well-formed image or font file(s) were let through without being read as code (their printable text was still screened): .claude-plugin/icon.png.

### Also on the page

- "Auto-publish passing versions" is ticked at first: "When on, a later version that passes its checks can go live without you selecting Publish, or wait for an Anthropic reviewer. Your first version is published by you or a reviewer."
- "New commits on a branch are picked up and scanned (a tag stays on its commit)." "The directory checks your tracked branch about every 6 hours."
- "Kept in this tab until you close it": the form keeps nothing before the submission.
- The steps after Source are Content, Listing, Data handling, Compliance, and Review and submit. T2 didn't open them.
