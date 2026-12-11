<!--
BareBones Projects | CULTURE BY CONCEPT
Designed by: Justin Levesque-Welsch
SPDX-FileCopyrightText: 2026 BareBones Projects
SPDX-License-Identifier: MIT
-->
# // OMARCHY SKILL HUB

**BAREBONES PROJECTS · CULTURE BY CONCEPT**
Designed by **Justin Levesque-Welsch**

[![Verify & Package](https://github.com/BareBones-Projects/omarchy-plugins-skill-hub/actions/workflows/verify.yml/badge.svg)](https://github.com/BareBones-Projects/omarchy-plugins-skill-hub/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-white)](LICENSE)
[![Native UI: QML](https://img.shields.io/badge/native_UI-QML-white)](Panel.qml)

**Your agent skills, one native Omarchy workspace.** Create reusable instructions, assign them to your coding agents, and explicitly sync them from a desktop panel. Keep MCP definitions and AI provider settings alongside your skills.

The v0.4.0 package combines a Quickshell bar widget with a Python standard-library backend. No pip or npm dependencies are required for the native runtime. Desktop rendering must be verified against your installed Omarchy shell; passing backend tests alone does not establish desktop compatibility.

[Install](#quick-start) · [Use the hub](#your-first-skill) · [Develop](#developer-workflow) · [Troubleshoot](#troubleshooting) · [Contribute](CONTRIBUTING.md)

## What you can do

| Workspace | Available behavior |
| --- | --- |
| **Skills** | Create instructions, search titles, toggle skills, assign agents, and explicitly sync managed `SKILL.md` files. |
| **MCP** | Save a local catalog of stdio or HTTPS server definitions. Agent registration and server execution are separate steps. |
| **System AI** | Send a message through a configured Ollama, OpenAI, or Anthropic provider. |
| **Config** | Select the provider and model. The native panel inherits Omarchy colors. |
| **Desktop** | Open from `[ SKILLS ]` on the bar or the application launcher. |

Agent destinations currently implemented by the backend:

| Agent | Managed skill destination |
| --- | --- |
| Codex | `~/.agents/skills/<slug>/SKILL.md` |
| Claude Code | `~/.claude/skills/<slug>/SKILL.md` |
| OpenCode | `~/.config/opencode/skills/<slug>/SKILL.md` |
| Gemini CLI | `~/.gemini/skills/<slug>/SKILL.md` |

These are the package's configured destinations. Check your agent's own skill-discovery configuration if a synced skill does not appear.

## Quick start

You need an Omarchy desktop with the plugin API, `omarchy-shell`, Python 3.10+, Git, and a running user session. The current launcher uses `/usr/bin/python`. Qt QML tools are useful for development. No root installation is needed.

```bash
omarchy plugin add https://github.com/BareBones-Projects/omarchy-plugins-skill-hub.git --enable
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/install.sh
omarchy-shell shell rescanPlugins
```

**Run both installation steps.** Adding the plugin installs its QML files; Omarchy does not execute the Python backend installer for you. The second command installs the backend, two CLI launchers, and an application-menu entry.

Open **Omarchy Skill Hub** from the launcher or click **[ SKILLS ]**. If the widget is missing:

```bash
omarchy bar put barebones.skill-hub --section right
```

See [installation and recovery](INSTALLATION.md) for upgrade and removal instructions.

## Your first skill

1. Open **SKILLS** and enter a unique skill name and its instructions.
2. Select **CREATE**. New skills initially target **All** supported agents.
3. Choose a specific agent in the skill's assignment dropdown if needed.
4. Select **SYNC TO AGENTS** to write enabled skills to their destinations.

Creating or toggling a record changes the local database. Sync applies those choices to agent directories. Existing unmanaged `SKILL.md` files produce a conflict instead of being overwritten. Disabling a managed skill removes its exported file on the next sync. Review the CLI sync response when you need per-agent results; the panel currently shows only generic completion feedback.

Plain instructions receive generated YAML frontmatter. Existing frontmatter is preserved. Skill names become lowercase, hyphenated slugs, up to 64 characters.

## Configure AI

In **CONFIG**, select a provider and enter a model available to you. For Ollama, start your local server and make sure the chosen model is installed. The backend contacts `http://127.0.0.1:11434/api/chat`; its default model is `llama3.2`.

For a cloud provider, create the local credential file with restricted permissions:

```bash
install -d -m 700 ~/.config/omarchy-skill-hub
(umask 077; touch ~/.config/omarchy-skill-hub/provider.env)
chmod 600 ~/.config/omarchy-skill-hub/provider.env
```

Edit that file locally with the key you need:

```dotenv
OPENAI_API_KEY=your-key-here
# Or:
ANTHROPIC_API_KEY=your-key-here
```

The file accepts simple `KEY=value` lines; it is parsed, never sourced as shell code. Cloud chat sends your entered message to the selected provider and may incur provider charges. The native panel starts requests on demand; it does not start a background HTTP service.

## CLI reference

After installing the backend:

```bash
omarchy-skill-hubctl status
omarchy-skill-hubctl skills
omarchy-skill-hubctl create 'Review checklist' 'Check behavior, tests, and public documentation.' Codex
omarchy-skill-hubctl provider-set ollama llama3.2
omarchy-skill-hubctl mcp
```

Commands return JSON. For a skill ID returned by `create` or `skills`, use `toggle <id> true|false` or `assign <id> <agent>`. `sync --confirm` writes or removes Hub-managed exports; invoke it only when ready to apply those changes. See [the developer reference](docs/DEVELOPMENT.md) for stdin RPC and isolation examples.

## Local storage

| Location | Purpose |
| --- | --- |
| `~/.local/share/omarchy-skill-hub/skills.sqlite3` | Skill records, assignments, and provider/model settings |
| `~/.local/share/omarchy-skill-hub/runtime/` | Installed Python runtime |
| `~/.config/omarchy-skill-hub/config.json` | UI preferences |
| `~/.config/omarchy-skill-hub/mcp.json` | MCP catalog |
| `~/.config/omarchy-skill-hub/provider.env` | Local API keys; mode `600` required |
| `~/.local/bin/omarchy-skill-hub{,ctl}` | Desktop launcher and JSON CLI bridge |

Config and data locations honor `XDG_CONFIG_HOME` and `XDG_DATA_HOME`. Agent destinations and launcher scripts use the user's home directory. Back up the database and configuration before moving machines; credentials should stay private.

## Developer workflow

```bash
git clone https://github.com/BareBones-Projects/omarchy-plugins-skill-hub.git
cd omarchy-plugins-skill-hub
python -m unittest discover -s tests -v
python scripts/check-repo.py
bash scripts/build-release.sh
```

The check script validates file attribution, JSON, Python syntax, Bash syntax, and JavaScript syntax (Node.js required for that last check). Optional npm aliases provide `npm test` and `npm run lint` without installing dependencies.

Build output is `dist/omarchy-skill-hub-v0.4.0.zip` and a matching `.sha256` file. The archive uses sorted paths and fixed timestamps. GitHub Actions runs checks and uploads the package as a workflow artifact; it does not publish a GitHub Release or verify a live Wayland desktop.

| Source | Responsibility |
| --- | --- |
| `BarWidget.qml`, `Panel.qml` | Native bar entry and tabbed popup |
| `app/core.py` | SQLite records, assignments, and skill export |
| `app/native_cli.py` | JSON commands and stdin RPC |
| `app/server.py` | Provider calls and legacy loopback server |
| `bin/` | Per-user installation, removal, launchers, diagnostics |
| `tests/` | Offline backend and installer regression tests |
| `skills/omarchy-skill-hub/` | Agent instructions for operating this package |
| `web/`, `extension/` | Legacy browser UI and selection-capture source |

**Legacy browser capture is not part of the native install.** The extension opens a loopback page on port 8765 and requires the separate legacy server. Installing the native widget does not make that extension operational.

Read [DEVELOPMENT.md](docs/DEVELOPMENT.md) for the development loop and release checklist.

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| Widget appears but commands fail | Run `bin/install.sh` again, then `~/.local/bin/omarchy-skill-hubctl status`. |
| Panel fails to load | Run `omarchy agent look plugin <plugin-directory>` and inspect QML errors and shell logs. |
| No skill appears in an agent | Check assignment, enabled state, sync results, destination conflicts, and agent discovery settings. |
| Cloud chat rejects credentials | Check the provider, model, key name, and `chmod 600` permissions. |
| Ollama chat fails | Check that its local server is running and the selected model is installed. |

```bash
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/doctor.sh
omarchy plugin validate ~/.config/omarchy/plugins/barebones.skill-hub
qs log -p "$OMARCHY_PATH/shell" --tail 100
```

The doctor prints findings for inspection; its exit status is not a comprehensive health gate. Include redacted errors, Omarchy version, and reproduction steps in [an issue](https://github.com/BareBones-Projects/omarchy-plugins-skill-hub/issues).

## Uninstall

```bash
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/uninstall.sh
omarchy plugin remove barebones.skill-hub
```

This removes the runtime and launchers. Your database, credentials, and exported agent skills remain. Older v0.2 user services are retired during installation and removal.

## Contributing and license

Start with [CONTRIBUTING.md](CONTRIBUTING.md). Useful contributions include desktop compatibility fixes, translation support, actionable sync feedback, and regression tests. These are contribution opportunities, not claims of completed features.

Code is licensed under [MIT](LICENSE). See [COPYRIGHT.md](COPYRIGHT.md) for the BareBones signature convention and schema-safe file notices. Third-party names and marks belong to their respective owners; agent and provider names do not imply endorsement.

---

**BareBones Projects · CULTURE BY CONCEPT**
Designed by Justin Levesque-Welsch. Copyright (c) 2026 BareBones Projects. Licensed under MIT.
