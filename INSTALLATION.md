# OmaSkills Manager: installation and migration

## Stage 1: rename and migration

Rename the GitHub repository from `omarchy-plugins-skill-hub` to `omaskills-manager` in **Settings → General** after the release PR merges. The connected GitHub tools cannot rename a repository.

```bash
omarchy plugin add https://github.com/BareBones-Projects/omaskills-manager.git --enable
bash ~/.config/omarchy/plugins/barebones.omaskills-manager/bin/install.sh
omarchy-shell shell rescanPlugins
```

The installer transfers the legacy SQLite database (using SQLite backup) and `provider.env`, `config.json`, `mcp.json` when new destinations are absent. It preserves the original data, disables the old service, retires the old launcher, and never deletes your agents' skills.

Once the new widget is validated, remove the old widget with `omarchy plugin remove barebones.skill-hub`. Do not rerun the old installer.

## Stage 2: portable skills

The native UI includes SKILL.md validation and export to the editor. The local backend also supports `skill-import` with reviewed Markdown and an agent target; no automatic agent sync.

## Verify

```bash
omarchy plugin validate ~/.config/omarchy/plugins/barebones.omaskills-manager
bash ~/.config/omarchy/plugins/barebones.omaskills-manager/bin/doctor.sh
python -m unittest discover -s tests -v
```

To re-run safe migration from the repository checkout: `python -m app.migration`.

## Browser

Load unpacked the `extension/` directory and run `bash bin/register-browser.sh EXTENSION_ID`; reload the extension after native host registration.

## Removal

```bash
bash ~/.config/omarchy/plugins/barebones.omaskills-manager/bin/uninstall.sh
omarchy plugin remove barebones.omaskills-manager
```

User databases and credentials are preserved.
