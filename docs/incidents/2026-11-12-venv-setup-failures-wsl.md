# Incident: Python virtual environment failures in WSL

**Date:** 2026-11-12
**Environment:** local development

## Summary
Installing FastAPI failed, then recreating the virtual environment failed too.

## How I found it
Errors in the terminal when running `pip install` and `python3 -m venv`.

## What caused it
- `pip install` failed with `externally-managed-environment`. `which pip` returned `/usr/bin/pip`, so the venv was not active in that terminal and pip was targeting the system Python.
- `python3 -m venv .venv` then failed with `ensurepip is not available`, because Ubuntu on WSL does not ship venv support by default.
- I also looked for `activate` in the wrong folder: a Windows venv keeps it in `Scripts/`, and a Linux venv keeps it in `bin/`.

## How I fixed it
- Activated the venv with `source .venv/bin/activate` and checked with `which pip`.
- Installed the missing package with `sudo apt install python3.12-venv`, deleted the broken `.venv` and recreated it inside WSL.
- Used `python -m pip` instead of plain `pip`, because the folder name contains spaces, which can break the pip launcher inside a venv.
- Did not use `--break-system-packages`.

## What I changed so it doesn't happen again
- Create and use the venv only from WSL terminals.
- Activate the venv in every new terminal and check `which pip`.
- Keep the folder name free of spaces if it causes more trouble.
