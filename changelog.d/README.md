# Changelog fragments

One file per pull request, named `<topic>.<type>.md`, where type is one of `added`, `changed`, `deprecated`, `removed`, `fixed` or `security`. It holds one or more `- ` entries written as they will read in [CHANGELOG.md](../CHANGELOG.md); indent continuation lines by two spaces.

New files never conflict, where lines added at the top of the changelog did. `python3 scripts/changelog.py preview` shows the next release's section; `python3 scripts/changelog.py release X.Y.Z YYYY-MM-DD` folds the fragments into the changelog and deletes them.
