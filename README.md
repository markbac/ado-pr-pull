# ado_pr_pull

Review Azure DevOps Server pull requests locally. Standard library Python 3.9+, no installs.

## Setup

```powershell
.\pr_pull.ps1 --add-repo myrepo "https://<server>/tfs/<collection>/<project>/_git/<repo>"
.\pr_pull.ps1 --set-pat
```

The PAT needs Code (Read), plus Code (Read & write) to post comments and Build (Read) for static analysis.

## Use

```powershell
.\pr_pull.ps1 12345 --serve     # local web UI: browse, comment, post, then quit
.\pr_pull.ps1 12345 --html      # offline review.html
.\pr_pull.ps1 --help
```

## What it does

- Original, per-iteration versions and diffs, whitespace ignored by default
- Comments shown in place, reply, set status, add new comments, post after confirmation
- Static analysis from pipeline warnings and artifacts (SARIF, cppcheck XML, gcc-style text, C-STAT diff report), plus built-in checks and optional cppcheck
- Churn, complexity, file history and a "where to look first" overview

## Settings and secrets

Nothing server-specific, no token and no repo is stored in this repository or in the code. Settings
live in `%APPDATA%\ado_pr_pull\` (`tokens.json`, `repos.json`). The PAT file is plain text protected
by your Windows profile permissions only, so use a short-lived, narrowly scoped PAT, or set the
`ADO_PAT` environment variable instead and nothing is saved.

## Layout

- `pr_pull.py`, `pr_pull.ps1`: launchers
- `ado_pr_pull/`: the package (`api`, `config`, `pull`, `analysis`, `insight`, `post`, `server`, `viewer`)
- `ado_pr_pull/viewer/`: page template, stylesheet and numbered JavaScript parts, assembled into one page
- `tests/`: unit and end-to-end tests against a fake Azure DevOps server

## Tests

```powershell
python -m unittest discover -s tests -t .
```

Standard library only. The JavaScript syntax test runs if `node` is installed. A secrets scan fails if
a PAT-shaped string, a real server name or a saved settings file ends up in the tree.
