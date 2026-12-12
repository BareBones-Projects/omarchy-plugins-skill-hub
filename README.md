# // OMARCHY SKILL HUB

**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

Native Omarchy Quattro dropdown panel for **Skills / MCP / System AI / Config**. Purely monochrome, with Omarchy-aware palette tokens. Released as source with reproducible ZIP build, SHA-256 checksum, GitHub Actions checks, and an XDG-compliant per-user installer.

## Install

```bash
omarchy plugin add https://github.com/BareBones-Projects/omarchy-plugins-skill-hub.git --enable
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/install.sh
omarchy-shell shell rescanPlugins
```

Full setup and recovery: [INSTALLATION.md](INSTALLATION.md).

**Important:** Omarchy does **not** execute an install hook when adding a marketplace plugin. The Python backend and `.desktop` launcher require the explicit second step. The widget is a native Quickshell popup, not a browser page.

## Features

- **Skills:** Create, search, enable/disable, assign to Codex, Claude Code, OpenCode or Gemini CLI, then explicitly sync. App-owned skills only; unmanaged skills must not be overwritten.
- **MCP:** View and save local MCP server definitions. This is a catalog, *not* automatic registration or execution by remote agents.
- **AI:** Chat to a chosen Ollama / OpenAI / Anthropic provider. OpenAI and Anthropic require provider API keys.
- **Config:** User-owned XDG data under `~/.config/omarchy-skill-hub` and `~/.local/share/omarchy-skill-hub`.
- **Launcher:** Application-menu icon and an Omarchy bar widget open the same Quickshell dropdown.
- **Theme:** Uses `Commons.Color` and standard Omarchy font/spacing conventions where available.

## Verify

```bash
bash bin/doctor.sh
bash scripts/build-release.sh
```

To validate the actual native shell, use `omarchy plugin validate`, `qmllint`, and a click/Escape test on Omarchy. GitHub CI does not include a running Omarchy/Wayland session.

## Provider settings

Place `OPENAI_API_KEY=...` or `ANTHROPIC_API_KEY=...` in `~/.config/omarchy-skill-hub/provider.env` and use `chmod 600` on the file. Do not commit credentials. Local Ollama needs a separately running Ollama server/model. Provider calls transmit chat text to the chosen provider.

## Uninstall

```bash
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/uninstall.sh
omarchy plugin remove barebones.skill-hub
```

The database and private settings survive uninstall. No `sudo`, background web server, or remote installer is required.

## License

MIT for code, subject to third-party asset rights.  
© 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.

## v0.5.0 native Markdown and browser capture

The four tabs now fit the popup width, including Config. Open **SKILLS** to edit Markdown in the `SKILL.md` editor. **OPEN EXISTING SKILL** loads an existing record for editing; **SAVE MARKDOWN** persists edits. **SYNC TO AGENTS** is still an explicit action.

The **CONFIG** tab has **SCAN FOLDERS** and **REPAIR APP FOLDERS**. Repair only creates the Skill Hub XDG config/data directories, never changes agent-specific directories or ownership.

### Browser extension (Chromium/Chrome/Brave)

1. Install the native backend (`bash bin/install.sh`).
2. Open `chrome://extensions`, enable Developer Mode, and **Load unpacked** the repository's `extension/` directory.
3. Copy the extension ID (32 letters), then run `bash bin/register-browser.sh <EXTENSION_ID>` from the repository checkout.
4. Reload the extension. Right-click selected text and choose **Send selection to Skill Hub draft**; or right-click the page and choose **Scan page into Skill Hub draft**. Clicking the extension icon also captures the current webpage. This works only on ordinary HTTP(S) pages; browser internal pages are excluded.
5. Open native **[ SKILLS ]** → **CAPTURED PAGES** → **REFRESH CAPTURES** → **LOAD AS .MD**, or choose **AI DRAFT** to use your configured Ollama/OpenAI/Anthropic model. Review, edit and **CREATE SKILL**. Only **SYNC TO AGENTS** deploys it.

Capture is user-initiated, not automatic browsing. The local Chrome native-messaging host uses the extension ID as an allow-list; it does not open a local HTTP listener. Captured text is untrusted and must be reviewed. AI DRAFT sends page text to the selected provider and requires provider/model configuration and credentials; no claim of verified content or executable correctness. The extension never scans every tab or the user's browsing history.
