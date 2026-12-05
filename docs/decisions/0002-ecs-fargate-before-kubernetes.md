# 0002: Deploy on ECS Fargate before Kubernetes

**Date:** 2026-11-08
**Status:** Accepted (not built yet)

## Context
I want a deployed, working project quickly, and I only have a few hours a week alongside two jobs and a job search.

## Options considered
Go straight to EKS with Helm and ArgoCD, or start on ECS Fargate and move to Kubernetes later.

## Decision
Build the compact version on ECS Fargate first (Terraform, RDS, HTTPS, GitHub Actions with OIDC). Kubernetes, EKS and ArgoCD become a separate project afterwards.

## Consequences
- A smaller scope gets the project live sooner and gives me something real to show in applications.
- Moving from ECS to Kubernetes later is a realistic migration, and gives me a story to tell.
- Trade-off: Kubernetes depth arrives later.
