<!--
BareBones Projects | CULTURE BY CONCEPT
Designed by: Justin Levesque-Welsch
SPDX-FileCopyrightText: 2026 BareBones Projects
SPDX-License-Identifier: MIT
-->
# Developer reference

## Fast feedback

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python scripts/check-repo.py
bash scripts/build-release.sh
```

Python 3.10+ is required by the source syntax; CI uses Python 3.12. Node.js is used only to syntax-check the legacy JavaScript. No dependency installation is required. Prefer pnpm if dependencies are introduced later, and obtain confirmation before adding production dependencies.

## Exercise the CLI without touching your data

```bash
task_home=$(mktemp -d)
HOME="$task_home" XDG_DATA_HOME="$task_home/data" XDG_CONFIG_HOME="$task_home/config" \
  python -m app.native_cli status
```

Reuse the same environment prefix when testing create, assign, toggle, or sync. Agent exports derive from `HOME`, so isolate that too. Never use the real user database for tests.

The panel invokes `omarchy-skill-hubctl rpc` and sends a single JSON line on stdin:

```json
{"args":["create","Review checklist","Check tests and documentation.","Codex"]}
```

This keeps instruction content out of process arguments. The CLI prints JSON on success, and supported validation errors go to stderr with exit code 2. Each request invokes a short-lived Python process. Provider chat can wait up to the configured 90-second HTTP timeout.

## Desktop verification

```bash
omarchy plugin validate "$PWD"
omarchy agent look plugin "$PWD"
qmllint -I "$OMARCHY_PATH/shell" BarWidget.qml Panel.qml
```

Inspect the preview image and all logged errors. A visible bar label does not prove the popup loaded. On a desktop installation, check opening, Escape dismissal, tab changes, scrolling, create/assign/toggle, explicit sync results, and provider failure feedback. Do not substitute backend tests for this check.

Only user plugin files should be edited; never patch `/usr/share/omarchy` to make a plugin pass. Use installed shell components as API references. Dynamic QML text must use `Text.PlainText`.

## Release checklist

- Keep versions aligned in `manifest.json`, `plugin.json`, and `.codex-plugin/plugin.json`.
- Update the changelog and public documentation for behavior changes.
- Run tests and repository checks, then build the archive.
- Build twice and compare SHA-256 checksums for identical source content.
- Verify desktop behavior on the supported Omarchy version before claiming native readiness.
- Review archive contents for credentials, caches, and untracked local files.

The build uses a fixed file timestamp and sorted archive paths. Do not put generated output or private files in the source tree. GitHub Actions uploads artifacts; release publication remains a separate maintainer action.
