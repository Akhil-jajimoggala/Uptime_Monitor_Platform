# 0008: Separate pipelines for develop and main

**Date:** 2026-12-05
**Status:** Accepted

## Context
`develop` holds work in progress that may have bugs. `main` should only hold code that is fit for users. I wanted each branch to have its own pipeline with its own checks, and I didn't want the two pipelines to depend on each other's code.

## Options considered
- One CI workflow that the release workflow reuses.
- Separate workflows with their own copy of the checks.
- Building the Docker image on every pull request, or only running tests on pull requests.

## Decision
Three independent workflows:
- **CI** runs on every push to `develop`: tests against a throwaway Postgres, then a Docker image build.
- **PR Tests** runs on any pull request and only runs the tests.
- **Release** runs on every push to `main`: tests, then an image build, then a deploy job that pauses for manual approval through the `production` environment.

## Consequences
- The test job is copied between the workflow files. If the test setup changes, I have to change it in each file.
- The image released from `main` is built again from `main`, not promoted from `develop`. My own tests on `main` are what vouch for it.
- Nothing blocks a bad merge reaching `main`, but the release pipeline stops it before it can be deployed. A branch rule requiring PR Tests to pass is an option later.
- The approval gate depends on a repo setting (a required reviewer on the `production` environment), not on the workflow file. The repo is public, so this is available on the free plan.
- PR runs skip the image build to stay fast. Dockerfile mistakes show up in CI on `develop` and again in the release build.
