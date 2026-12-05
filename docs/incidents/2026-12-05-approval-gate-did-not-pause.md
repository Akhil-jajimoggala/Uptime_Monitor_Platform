# Incident: production approval gate did not pause

**Date:** 2026-12-05
**Environment:** GitHub Actions (release pipeline on `main`)

## Summary
After merging `develop` into `main`, the release pipeline ran straight through the `Deploy to production` job without stopping for approval, even though the workflow had `environment: production`.

## How I found it
I tested the gate by merging into `main` and watching the run. I expected it to pause at the deploy job. It ran immediately.

## What caused it
- `environment: production` in the YAML does not create a gate on its own. If the environment doesn't exist, GitHub creates it automatically with no rules.
- An environment with no required reviewer has nothing to wait for, so the job runs straight away.
- The deploy step only prints a message at this stage, so nothing real was deployed.

## How I fixed it
- In the repo's Settings, under Environments, I opened `production` and added myself as a required reviewer.
- The repo is public, so this option is available on the free plan.
- Retested with another merge: the deploy job showed Waiting with a Review deployments button, and ran only after I approved it.

## What I changed so it doesn't happen again
- Wrote the dependency into decision record 0008: the gate comes from a repo setting, not from the workflow file.
- When I add real deploy steps in the AWS phase, I'll test the gate first with the harmless `echo` step.
