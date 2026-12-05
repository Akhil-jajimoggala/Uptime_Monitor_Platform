# Uptime_Monitor_Platform

> A Python uptime monitoring platform on AWS, built with Terraform, Docker and GitHub Actions CI/CD, and run like production: automated deployments, monitoring, and written-up incidents and decisions.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-844FBA?logo=terraform&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?logo=amazonaws&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20progress-orange)

<!-- Once CI exists, add:
![CI](https://github.com/<your-username>/Uptime_Monitor_Platform/actions/workflows/ci.yml/badge.svg)
-->

---

## Why this project exists

I wanted one real project that is **deployed, broken and fixed**, not a tutorial clone. This platform watches a list of URLs, records whether they are up and how fast they respond, and alerts me when something fails.

The app is deliberately small. The point is everything around it: infrastructure as code, automated delivery, observability, and honest write-ups of what went wrong and how I fixed it.

## What it does

- Add URLs to monitor through an API
- Check each URL on a schedule and record status code and response time
- Store check history in PostgreSQL
- Send an alert after repeated failures
- Expose current status and history through the API

## Project status

I'm building this in phases and documenting every step. See the [journal](docs/journal/) for weekly progress.

- [x] **Phase 1: App.** Checker script, FastAPI endpoints, tests, Postgres with Docker Compose
- [ ] **Phase 2: Containers and CI.** Dockerfiles, GitHub Actions for tests and image builds
- [ ] **Phase 3: AWS with Terraform.** VPC, ECR, RDS, ECS Fargate, HTTPS
- [ ] **Phase 4: Delivery and monitoring.** Deploy via GitHub Actions with OIDC, CloudWatch logs and alerts
- [ ] **Phase 5: Incidents and polish.** Deliberate failures, post-mortems, architecture diagram, demo
- [ ] **Next project: Kubernetes.** Split into services, EKS with Helm, GitOps with ArgoCD

## Architecture

> Target architecture for the AWS deployment. This will be updated as each phase lands.

```mermaid
flowchart LR
    Dev[Developer] -->|git push| GH[GitHub]
    GH --> CI[GitHub Actions<br/>test, build, deploy]
    CI -->|push image| ECR[AWS ECR]
    ECR --> ECS[ECS Fargate<br/>API + checker]
    ECS --> RDS[(RDS PostgreSQL)]
    ECS --> CW[CloudWatch<br/>logs and alerts]
    ALB[Load balancer<br/>HTTPS] --> ECS
    User[User] --> ALB
    ECS -->|webhook| Alert[Alert channel]
```

## Tech stack

| Area | Choice |
|---|---|
| Language and API | Python 3.12, FastAPI |
| Database | PostgreSQL (Amazon RDS in the cloud) |
| Containers | Docker, Docker Compose |
| Infrastructure as code | Terraform |
| Cloud | AWS (ECS Fargate, RDS, ECR, ALB, Route 53, CloudWatch) |
| CI/CD | GitHub Actions with OIDC (no stored AWS keys) |
| Testing | pytest |

## Repository layout

```
Uptime_Monitor_Platform/
├── app/                 # FastAPI service and checker (split into services later)
├── infra/terraform/     # AWS infrastructure
├── .github/workflows/   # CI/CD pipelines
├── docs/
│   ├── journal/         # weekly progress notes
│   ├── decisions/       # architecture decision records
│   └── incidents/       # post-mortems
├── docker-compose.yml
└── README.md
```

## Getting started (local)

> Instructions will be finalised once Phase 1 is complete.

```bash
git clone https://github.com/<your-username>/Uptime_Monitor_Platform.git
cd Uptime_Monitor_Platform
docker compose up --build
```

The API will be available at `http://localhost:8000`, with interactive docs at `/docs`.

## API endpoints (planned)

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/healthz` | Health check for load balancers and probes |
| `POST` | `/monitors` | Add a URL to monitor |
| `GET` | `/monitors` | List monitors with current status |
| `GET` | `/monitors/{id}/history` | Recent checks for a monitor |

## Decisions

Each major choice gets its own short record, covering the context, options considered, the choice, and the trade-offs.

| # | Decision | Status |
|---|---|---|
| 0001 | [Use FastAPI and PostgreSQL](docs/decisions/0001-fastapi-and-postgres.md) | Accepted |
| 0002 | [Deploy on ECS Fargate before Kubernetes](docs/decisions/0002-ecs-fargate-before-kubernetes.md) | Accepted (not built yet) |
| 0003 | [Run PostgreSQL in Docker Compose, pinned and persistent](docs/decisions/0003-postgres-in-docker-compose.md) | Accepted |
| 0004 | [Normalise URLs when a monitor is added](docs/decisions/0004-url-normalisation.md) | Accepted |
| 0005 | [Don't reuse ids, and delete history with the monitor](docs/decisions/0005-ids-and-history-on-delete.md) | Accepted |
| 0006 | [One endpoint for adding single or multiple monitors](docs/decisions/0006-single-add-endpoint.md) | Accepted |
| 0007 | [One Docker image for the API and the worker](docs/decisions/0007-one-image-two-services.md) | Accepted |

See [`docs/decisions/`](docs/decisions/).

## Incidents

I break things on purpose, then write up what happened: what broke, how I found it, how I fixed it, and what changed so it doesn't happen again.

| Date | Incident | Write-up |
|---|---|---|
| 2026-11-10 | Checker script bugs found in review | [write-up](docs/incidents/2026-11-10-checker-script-bugs.md) |
| 2026-11-12 | Python virtual environment failures in WSL | [write-up](docs/incidents/2026-11-12-venv-setup-failures-wsl.md) |
| 2026-11-13 | Git: develop not on GitHub, then rejected push | [write-up](docs/incidents/2026-11-13-git-branch-sync-problems.md) |
| 2026-11-13 | Commit made as the root user | [write-up](docs/incidents/2026-11-13-commit-made-as-root.md) |
| 2026-11-13 | Tests broke after moving to Postgres | [write-up](docs/incidents/2026-11-13-tests-broke-after-postgres.md) |
| 2026-11-13 | API accepted URLs the checker couldn't use | [write-up](docs/incidents/2026-11-13-bad-urls-accepted-by-api.md) |
| 2026-11-13 | python-dotenv missing from requirements.txt | [write-up](docs/incidents/2026-11-13-dotenv-missing-from-requirements.md) |
| 2026-12-05 | Duplicate class silently overrode the new model | [write-up](docs/incidents/2026-12-05-duplicate-class-overrides-model.md) |
| 2026-12-05 | Worker went silent when the database stopped | [write-up](docs/incidents/2026-12-05-worker-silent-hang.md) |

See [`docs/incidents/`](docs/incidents/).

## Progress log

Weekly notes live in [`docs/journal/`](docs/journal/). Each entry covers what I built, what broke, what I learned, and what's next.

## Cost notes

AWS resources are created and destroyed with Terraform, and a billing alarm is set up before anything else. Monthly running cost will be tracked here once the service is live.

## Author

**Akhil Jajimoggala**: MSc Computer Science student and DevOps engineer based in London.
[LinkedIn](https://www.linkedin.com/in/your-profile) · [GitHub](https://github.com/your-username)

## License

MIT. See [LICENSE](LICENSE).
