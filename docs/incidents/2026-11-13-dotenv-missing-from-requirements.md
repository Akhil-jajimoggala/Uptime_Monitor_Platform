# Incident: python-dotenv missing from requirements.txt

**Date:** 2026-11-13
**Environment:** local development

## Summary
A dependency was installed in my venv but absent from `requirements.txt`.

## How I found it
I noticed while reviewing `requirements.txt`, before building the container.

## What caused it
- I installed `python-dotenv` but ran `pip freeze` before it was installed, or wrote the file at the wrong time, so it never made it into `requirements.txt`.
- It worked on my machine because the package was in my venv. A Docker build or CI run would have failed with `ModuleNotFoundError: No module named 'dotenv'`.

## How I fixed it
- Installed it, then regenerated the file with `python -m pip freeze > app/requirements.txt`.
- Checked the file contained the expected packages with `grep`.

## What I changed so it doesn't happen again
- Run `pip freeze` after the last install, and check the file before containerising.
- CI installing from a clean environment will catch this class of bug automatically.
