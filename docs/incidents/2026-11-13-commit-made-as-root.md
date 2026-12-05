# Incident: Commit made as the root user

**Date:** 2026-11-13
**Environment:** local development

## Summary
I committed using git as the root user (with `sudo`), so the commit used the wrong identity and could leave files owned by root.

## How I found it
I noticed the commit had been made as root, not as my normal user.

## What caused it
- Running git with `sudo` uses root's git identity and can create files that my normal user then can't edit or commit.

## How I fixed it
- Undid the commit with `git reset HEAD~1`, which removes the last commit but keeps my changes in the working folder.
- Recommitted as my normal user.
- Checked identity and ownership with `git config user.name`, `git config user.email` and `ls -l`.

## What I changed so it doesn't happen again
- Never use `sudo` with git. If a command seems to need root, something else is usually wrong, such as file permissions.
- Only fix ownership with `sudo chown -R $USER:$USER .`, never with git.
