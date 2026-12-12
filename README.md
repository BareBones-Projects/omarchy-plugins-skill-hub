# // OMASKILLS MANAGER

**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

Native Omarchy Quattro **Skills / MCP / System AI / Config** popup, Markdown skill editing, browser capture, per-agent assignment, XDG paths, and theme-aware monochrome appearance.

## v0.6.0: two completed stages

**Stage 1 — Rename and migration.** Package, launcher, plugin ID (`barebones.omaskills-manager`), browser host, icon and user directories are renamed. Installer copies previous SQLite records and settings from `omarchy-skill-hub` **only when new files are missing**, preserving the originals and credentials for rollback.

**Stage 2 — Portable SKILL.md lifecycle.** Validation, import/export CLI commands, native panel validation/export buttons. Imported records do not sync to agents without explicit confirmation.

## Installation

This code is committed under the existing repository until the repository is renamed in GitHub **Settings → General → Repository name** from `omarchy-plugins-skill-hub` to `omaskills-manager`. The GitHub connector cannot change repository settings.

After GitHub rename:
```bash
omarchy plugin add https://github.com/BareBones-Projects/omaskills-manager.git --enable
bash ~/.config/omarchy/plugins/barebones.omaskills-manager/bin/install.sh
omarchy-shell shell rescanPlugins
```

Before GitHub rename, use `https://github.com/BareBones-Projects/omarchy-plugins-skill-hub.git` for the first command. Verify the new popup before removing old widget (`omarchy plugin remove barebones.skill-hub`).

## Native functions

- Search/create/edit/validate/export Markdown skill records, assign to Codex, Claude Code, OpenCode, or Gemini CLI, and explicitly sync to chosen agents.
- MCP server catalog (not automatic remote execution or agent registration).
- AI tab for Ollama, OpenAI and Anthropic. External calls send text to selected provider.
- Native Omarchy colors and folder diagnostics/repair under `~/.config/omaskills-manager` and `~/.local/share/omaskills-manager`.
- Chromium/Chrome/Brave right-click browser capture into local review queue. Optional AI drafting does not install skills automatically.

## CLI and extension

```bash
omaskills-managerctl skills
omaskills-managerctl skill-validate SKILL_ID
omaskills-managerctl skill-export SKILL_ID
bash bin/register-browser.sh YOUR_CHROME_EXTENSION_ID
```

Load unpacked `extension/` in `chrome://extensions` before registering browser. Native host ID: `com.barebones.omaskills`. Multiline SKILL.md import can use the CLI's JSON stdin RPC, avoiding command-line disclosure.

## Tests, diagnostics and uninstall

```bash
bash scripts/build-release.sh
bash bin/doctor.sh
bash ~/.config/omarchy/plugins/barebones.omaskills-manager/bin/uninstall.sh
omarchy plugin remove barebones.omaskills-manager
```

Omarchy QML/Wayland rendering and browser native-host messaging must be tested on a real destination machine; passing Python tests does not establish desktop compatibility.

See [INSTALLATION.md](INSTALLATION.md) and [ROADMAP.md](ROADMAP.md).

© 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
