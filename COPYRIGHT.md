<!--
BareBones Projects | CULTURE BY CONCEPT
Designed by: Justin Levesque-Welsch
SPDX-FileCopyrightText: 2026 BareBones Projects
SPDX-License-Identifier: MIT
-->
# BareBones signature and copyright

**BareBones Projects · CULTURE BY CONCEPT**
**Designed by: Justin Levesque-Welsch**
Copyright (c) 2026 BareBones Projects.

This repository's original code and documentation are distributed under the [MIT License](LICENSE). This notice does not restrict the permissions granted by that license. Third-party names, marks, and material retain their respective owners and terms.

## Per-file convention

Use these lines in the format's native comment syntax:

```text
BareBones Projects | CULTURE BY CONCEPT
Designed by: Justin Levesque-Welsch
SPDX-FileCopyrightText: 2026 BareBones Projects
SPDX-License-Identifier: MIT
```

Keep shell shebangs first and skill YAML frontmatter at the start. Markdown, HTML, and SVG use comments; Python, Bash, YAML, and ignore files use hash comments; QML and JavaScript use slash comments; CSS uses block comments.

Strict JSON files use adjacent `<filename>.license` notices. This keeps application and extension manifests valid without adding unsupported metadata keys. Sidecars apply to the named file and carry their own notice. The MIT license text retains its existing copyright and grant.

Run `python scripts/check-repo.py` to check attribution and source syntax before packaging. This is attribution metadata, not a cryptographic signature.
