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

Settings are kept in `%APPDATA%\ado_pr_pull\`. Nothing server-specific is built in.
