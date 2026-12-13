# DevOps Automation Lab

![CI Pipeline](https://github.com/yafeixu04/devops-automation-lab/actions/workflows/ci.yml/badge.svg)

An end-to-end DevOps lab demonstrating automated application
deployment, configuration management, continuous integration,
container security and application observability.

## Architecture

```mermaid
flowchart TD
    Client --> Nginx
    Nginx --> Flask
    Ansible --> DockerCompose
    DockerCompose --> Nginx
    DockerCompose --> Flask
    Prometheus -->|Scrape metrics| Flask
    Grafana -->|Query| Prometheus
    GitHubActions -->|Publish image| GHCR
```

## Technology Stack

- Python, Flask, Gunicorn
- Docker and Docker Compose
- Nginx reverse proxy
- Ansible and Jinja2
- GitHub Actions and Pytest
- Prometheus and Grafana
- pip-audit
- GitHub Container Registry

## Key Features

- Automated containerized application deployment
- Parameterized infrastructure configuration
- Automated unit and integration testing
- Application health checks
- Prometheus metrics collection and alerting
- Grafana dashboard provisioning
- Non-root container execution
- Read-only container filesystem
- Dependency security auditing
- Automated container image publishing

## Deployment

```bash
git clone https://github.com/yafeixu04/devops-automation-lab.git
cd devops-automation-lab
ansible-galaxy collection install community.docker
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
```

## Service Endpoints

| Service | URL |
|---------|-----|
| Application | http://localhost:8080 |
| Health check | http://localhost:8080/health |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

## Container Registry

```bash
docker pull ghcr.io/yafeixu04/devops-automation-lab:latest
```

## CI/CD Pipeline

1. Python unit testing
2. Dependency security auditing
3. Docker image building
4. Container integration testing
5. Monitoring configuration validation
6. Container image publishing to GHCR

## Project Scope

This project demonstrates a reproducible single-host DevOps
environment for development and learning purposes.


## AWS EC2 smoke-test results

Validated on an Ubuntu 24.04 EC2 instance using Ansible and Docker Compose.

| Check | Observed result |
| --- | --- |
| Ansible deployment | 9 tasks completed, `failed=0`, and the playbook reported `Deployment successful: healthy`. |
| HTTP through Nginx | `GET /health` returned HTTP 200 and `{"status":"healthy"}` over a temporary inbound rule restricted to the test client. |
| Monitoring | Grafana Explore returned `1` for `up{job="flask-api"}`, confirming that Grafana could query Prometheus and that the latest Flask scrape succeeded. |
| Access after the test | After removing the temporary TCP 8080 rule, the direct request timed out and `/health` still returned `healthy` when checked over SSH. |
