# DevOps CI/CD Demo — Containerized Task API

**Status:** Demonstration project. The source and workflow are provided; run them and push to your own GitHub repository before claiming a successful CI run or deployment.

## Overview
A small Flask REST API packaged with Docker and checked by GitHub Actions. It demonstrates automated tests, image building, non-root container execution, health checks, and Compose-based local operation.

## Architecture
```text
Git push / Pull Request
        |
        v
   GitHub Actions
        |
        +--> Install Python dependencies --> Run pytest
                                             |
                                      if tests pass
                                             v
                                      Build Docker image
```

## Files
- `app.py` — Flask API and health endpoint
- `tests/test_app.py` — automated tests
- `Dockerfile` — reproducible, non-root container image
- `compose.yaml` — local container orchestration
- `.github/workflows/ci.yml` — CI workflow

## Requirements
Python 3.12+, Docker Desktop/Engine with Compose, Git.

## Run locally
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -v
python app.py
```
Visit `http://localhost:5000/health`.

## Run with Docker
```bash
docker compose up --build -d
docker compose ps
curl http://localhost:5000/health
curl http://localhost:5000/api/tasks
docker compose down
```

Create a task:
```bash
curl -X POST http://localhost:5000/api/tasks -H "Content-Type: application/json" -d '{"title":"My Docker task"}'
```
PowerShell users may need `curl.exe` rather than the `curl` alias.

## GitHub Actions setup
1. Create a GitHub repository named `devops-ci-cd-task-api`.
2. In this folder run:
```bash
git init
git add .
git commit -m "Initial DevOps CI/CD demo"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/devops-ci-cd-task-api.git
git push -u origin main
```
3. Replace `YOUR-USERNAME` with your GitHub username.
4. Open the repository's **Actions** tab and inspect the workflow run.

The workflow runs on pushes to `main`, pull requests to `main`, and manual dispatch. It runs tests first; the Docker build job depends on successful tests.

## Useful commands
```bash
docker ps
docker logs task-api
docker inspect task-api
docker images
```

## Limitations and next steps
Tasks are stored in memory and reset when the process restarts. This demo does not publish an image or deploy to a cloud host. Possible extensions: GHCR publishing, vulnerability scanning, persistent storage, cloud deployment, metrics and dashboards.

## Portfolio wording — after you have run it
"Built a containerized Python REST API and an automated CI workflow using GitHub Actions. Added pytest coverage, Docker image build validation, non-root container execution, health checks, and Docker Compose configuration."

Only say the CI pipeline passed after you have a successful run visible in your GitHub Actions tab. Present this as a self-initiated demonstration project, not paid client work.
