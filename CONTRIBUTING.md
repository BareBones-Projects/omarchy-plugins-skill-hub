<!--
BareBones Projects | CULTURE BY CONCEPT
Designed by: Justin Levesque-Welsch
SPDX-FileCopyrightText: 2026 BareBones Projects
SPDX-License-Identifier: MIT
-->
# Contributing

Help make local agent skills easier to manage from Omarchy.

1. Open an issue describing the behavior or pick a focused fix.
2. Create a branch and keep changes scoped to that behavior.
3. Follow [the developer workflow](docs/DEVELOPMENT.md).
4. Run `npm test` after JavaScript edits and `npm run lint` before opening a pull request. Both are dependency-free aliases; Node.js and Python must be available.
5. Document changed public behavior in `docs/` and update the README when user commands change.
6. Include test results and describe any desktop checks you could not run.

Keep credentials out of commits and logs. Test installers and skill exports with temporary home/config/data directories. Preserve unmanaged agent files. Ask before adding production dependencies; prefer pnpm if package installation is required.

Add the BareBones signature and MIT copyright notice to new files using [COPYRIGHT.md](COPYRIGHT.md). Preserve original third-party notices. Do not claim BareBones authorship of vendored code.
