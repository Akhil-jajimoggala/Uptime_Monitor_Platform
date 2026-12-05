# 0007: One Docker image for the API and the worker

**Date:** 2026-12-05
**Status:** Accepted

## Context
The API and the worker share the same code, database layer and dependencies.

## Options considered
Two separate images, or one image started with a different command.

## Decision
Build one image from a single `Dockerfile`. Compose starts the API with the default command and the worker with `python worker.py`. The container runs as a non-root user, and `.env` is kept out of the image.

## Consequences
- One build and one set of dependencies to keep in sync.
- The database has a healthcheck and the other two services wait for it, so they don't start before Postgres is ready.
- Trade-off: the image contains code for both services. I may split it when I move to Kubernetes.
