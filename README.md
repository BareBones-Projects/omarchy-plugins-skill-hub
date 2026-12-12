# // OMASKILLS MANAGER

**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

![OmaSkills Manager documentation banner](assets/docs/omaskills-manager-title.svg)

## Production v0.7.0
Original curated 14-skill catalog covering security, SQL, server engineering, game development, Figma, ALT, BareBones, JustinBones, UE5, APIs, Obsidian and master coding. Templates are local-only until explicitly imported and synchronized.

```bash
omaskills-managerctl catalog
omaskills-managerctl catalog-import secure-code-review All
omaskills-managerctl skills
```

A separate HTML-free native Quickshell Skills/MCP/AI/Config panel is included. Skill capture is review-first; imported content does not automatically execute. Configuration and credentials remain under private XDG paths.

## Install on Omarchy

```bash
omarchy plugin add https://github.com/BareBones-Projects/omarchy-plugins-skill-hub.git --enable
bash ~/.config/omarchy/plugins/barebones.omaskills-manager/bin/install.sh
omarchy-shell shell rescanPlugins
```

The actual GitHub repo rename to `omaskills-manager` is not yet verified. Validate the native popup on your system before marketplace submission.

## Build

```bash
python scripts/refresh-directory-docs.py --check
bash scripts/build-release.sh
```

The release ZIP includes `folder-structure.txt`, one `alt-productions-{folder}.md` per directory and a custom PNG title artwork. See [SECURITY.md](SECURITY.md) and [ROADMAP.md](ROADMAP.md).

© 2026 BareBones Projects. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
