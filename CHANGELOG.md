# Changelog

## 0.4.0 (2026-12-10)
- Retire the legacy always-on systemd service during upgrades.
- Remove installed backend runtime during uninstall without deleting user skill records or API keys.
- Update native QML panel content declaration to Omarchy's documented `KeyboardPanel` pattern.
- Add diagnostic script, isolated upgrade regression, deterministic release ZIP with SHA-256, GitHub Actions artifact packaging, and deployment instructions.

## 0.3.1
- Native Quickshell dropdown, Skills / MCP / AI / Config tabs, app-menu icon, secure stdin RPC.

## v0.5.0 (2026-12-11)
- Responsive tab widths and bounded, wrapped controls.
- Native Markdown editor for existing and new skills.
- XDG app-folder diagnostics and controlled repair.
- Chromium right-click capture via opt-in native messaging, no retired HTTP backend.
- Capture review queue and optional AI-assisted draft generation.
- 17 regression tests; no native Omarchy rendering claimed.
