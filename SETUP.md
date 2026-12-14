# First-time setup (about 20 minutes)

## 1. Create the GitHub account

1. Go to <https://github.com/signup> and sign up with the company email (e.g. the SANEA Gmail). Username suggestion: `sanea-eg`.
2. Turn on two-factor authentication: *Settings > Password and authentication*.
3. Recommended: create a free organization so all three founders own it together: *+ (top right) > New organization > Free*. Name suggestion: `sanea-eg`. Invite Aya and Salah as members (they create their own GitHub accounts first).

## 2. Put this folder on GitHub

Option A, no command line:

1. *+ > New repository*, owner `sanea-eg`, name `sanea-docs`, **Private**, no README.
2. *Add file > Upload files*, drag in everything from this folder (including the hidden `.github` folder; on Mac press Cmd+Shift+. to show it).
3. Commit to `main`.

Option B, one command (needs [GitHub CLI](https://cli.github.com) and git):

```bash
gh auth login
bash scripts/bootstrap_github.sh sanea-eg sanea-docs
```

This creates the private repository, pushes the history, adds labels (revision, decision, mvp, content, srs, brand) and the milestones *MVP platform* and *MVP content* (31 Dec 2026), *Holiday programs live* (23 Jan 2027) and *Round 1* (6 Feb 2027).

## 3. Settings to check

1. *Settings > Actions > General > Workflow permissions*: **Read and write**. This lets the publish workflow create releases.
2. *Settings > Branches > Add rule* for `main`: require a pull request and the status check `check`. (On a free private repository this needs GitHub Team; without it, agree as a team to always use pull requests.)
3. Edit `.github/CODEOWNERS` and replace `@ALAA_GITHUB`, `@AYA_GITHUB`, `@SALAH_GITHUB` with real usernames.

## 4. Optional: let Claude open pull requests

In Claude, connect GitHub for this organization. Claude can then export an agreed Claude Doc to Markdown, bump its version and open the pull request for you.
