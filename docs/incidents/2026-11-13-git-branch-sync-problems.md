# Incident: Git: develop not on GitHub, then rejected push

**Date:** 2026-11-13
**Environment:** local development

## Summary
Two related git problems: the `develop` branch was missing on GitHub, and a later push was rejected.

## How I found it
I couldn't see `develop` on GitHub. Later `git push` failed with `non-fast-forward`, and `git pull` asked how to reconcile divergent branches.

## What caused it
- `develop` had only been created locally and never pushed, so GitHub didn't have it.
- Later, local and remote `develop` each had commits the other lacked (after I merged and pushed from different places), so git refused to overwrite either side.

## How I fixed it
- Pushed the branch and set its upstream with `git push -u origin develop`.
- Merged the remote commits with `git pull --no-rebase`, then pushed.
- Set `git config pull.rebase false` so git stops asking.
- Did not use `git push --force`, which would have overwritten commits on GitHub.

## What I changed so it doesn't happen again
- Run `git status` and `git branch -vv` before pushing.
- Push new branches with `-u` the first time.
- Never force push to fix a rejected push.
