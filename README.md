# // OMARCHY SKILL HUB

**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

Native Omarchy Quattro dropdown panel for **Skills / MCP / System AI / Config**. Monochrome styling with Omarchy palette tokens. Includes deterministic ZIP build, SHA-256 checksum, GitHub Actions validation, and XDG user installer.

## Install

```bash
omarchy plugin add https://github.com/BareBones-Projects/omarchy-plugins-skill-hub.git --enable
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/install.sh
omarchy-shell shell rescanPlugins
```

[Detailed installation and recovery](INSTALLATION.md). Omarchy **does not execute backend install hooks** when adding a marketplace plugin. The second step is required for native Python operations and application-menu entry. No browser page is launched.

## Features

- **Skills:** Create, search, enable/disable, assign to Codex, Claude Code, OpenCode or Gemini CLI, and explicitly sync. Unmanaged agent skills aren't overwritten.
- **MCP:** Local catalog of MCP definitions, not automatic registration or execution in agents.
- **System AI:** Chat through Ollama, OpenAI, or Anthropic with credentials supplied locally.
- **Config:** User-owned files under `~/.config/omarchy-skill-hub` and `~/.local/share/omarchy-skill-hub`.
- **Launcher:** Application-menu icon and [ SKILLS ] bar widget open the native Quickshell popup.
- **Theme:** Follows the active Omarchy palette.

## Build & diagnose

```bash
bash scripts/build-release.sh
bash bin/doctor.sh
```

Native shell checks must run on Omarchy: `omarchy plugin validate`, `qmllint`, and live click/Escape tests. GitHub Actions does not include Wayland.

## Provider configuration

Place `OPENAI_API_KEY=...` or `ANTHROPIC_API_KEY=...` into `~/.config/omarchy-skill-hub/provider.env`, then `chmod 600` the file. Never commit credentials. Ollama requires a local server and model; external providers receive chat text.

## Uninstall

```bash
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/uninstall.sh
omarchy plugin remove barebones.skill-hub
```

The SQLite database and credentials survive uninstall.

MIT-licensed code, subject to third-party asset rights.

© 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
