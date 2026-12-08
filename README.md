# Junior DevOps Project

A hands-on DevOps project demonstrating Linux administration,
Bash scripting, Git, Docker, CI/CD, Terraform and Azure.

## Technologies

- Ubuntu Linux (WSL2)
- Bash
- Git and GitHub
- Python / FastAPI (planned)
- Docker (planned)
- GitHub Actions (planned)
- Terraform (planned)
- Microsoft Azure (planned)

## Current Progress

- [x] Linux basics
- [x] File permissions
- [x] Process management
- [x] Nginx service management
- [x] Linux networking
- [x] Bash health-check script
- [x] Git and GitHub
- [x] FastAPI application
- [x] Docker
- [x] CI/CD pipeline
- [ ] Azure deployment

## Linux Administration

This project includes hands-on exercises covering:

- Linux file permissions
- Process management
- Systemd services
- Linux networking
- Bash scripting
- Nginx monitoring

## Docker & Docker Compose

The FastAPI application is containerized using Docker
and managed with Docker Compose.

### Features

- Python 3.14 Slim base image
- Docker layer caching
- Non-root container user
- Automated HTTP health checks
- Read-only root filesystem
- Temporary filesystem (tmpfs)
- CPU, memory and PID limits
- Dropped Linux capabilities
- No new privileges
- Custom bridge network
- Automatic restart policy

### Build and start

```bash
docker compose up -d --build
```

### Stop and start

```bash
docker compose stop
docker compose start
```

### Health check

```bash
curl http://127.0.0.1:80/health
```

### API documentation

http://127.0.0.1:8000/docs

### View application logs

```bash
docker compose logs -f app
```

## Nginx Reverse Proxy & Load Balancing

The application uses a hardened Nginx reverse proxy to distribute incoming HTTP requests across three FastAPI containers.

### Architecture

```text
Client (localhost:80)
         |
Nginx Reverse Proxy (8080)
         |
Docker Bridge Network
    |       |       |
  App 1   App 2   App 3
  :8000   :8000   :8000
```

### Implemented features

- Reverse proxy and backend port isolation
- Round-robin load balancing
- Dynamic Docker DNS service discovery
- Backend failover and passive health checking
- Rate limiting (5 requests/second, burst of 10)
- Proxy timeouts and retry policies
- Unique request identifiers
- HTTP security headers
- Non-root Nginx and FastAPI containers
- Read-only container filesystems
- CPU, memory and PID resource limits
- Linux capability removal
- Container health checks

### Start the infrastructure

```bash
docker compose up -d --build --scale app=3
```

### Available endpoints

| Endpoint | Description |
|---|---|
| `/` | Application homepage |
| `/health` | Application health status |
| `/instance` | Backend instance identifier |
| `/docs` | Interactive API documentation |

### Verify load balancing

```bash
for i in $(seq 1 9); do
    curl -fsS http://127.0.0.1/instance
    echo
    sleep 0.3
done
```

### Monitor containers

```bash
docker compose ps
docker compose logs -f nginx
docker stats --no-stream
```

### Current limitations

The infrastructure runs locally on a single host. HTTPS, infrastructure redundancy, automated CI/CD, cloud deployment
and centralized monitoring are planned for future stages.

## CI/CD Pipeline

[![CI Pipeline](https://github.com/APelovv/junior-devops-project/actions/workflows/ci.yaml/badge.svg?branch=main)](https://github.com/APelovv/junior-devops-project/actions/workflows/ci.yaml)

The project implements an automated CI/CD pipeline using GitHub Actions, incorporating automated testing, containerization, security scanning, infrastructure validation, and container image publishing.

### Pipeline Stages

| Stage | Technology | Purpose |
|---|---|---|
| Secret Scanning | Gitleaks | Detect sensitive information in Git history |
| Automated Testing | Pytest | Validate application functionality and configuration |
| Container Build | Docker | Build a hardened multi-stage image |
| Vulnerability Scanning | Trivy | Detect OS and Python package vulnerabilities |
| Integration Testing | Docker Compose | Validate the complete application infrastructure |
| Image Publishing | GHCR | Publish validated container images |

### Security Features

- Non-root container execution
- Read-only container filesystems
- Linux capability restrictions
- CPU, memory and process limits
- Automated secret detection
- Vulnerability scanning and security quality gates
- GitHub Secrets and Variables
- Protected main branch with required status checks
- Nginx security headers and rate limiting

### Build Once Strategy

The application image is built once, scanned, transferred between pipeline jobs as an artifact, tested and published without rebuilding.

### Container Registry

Validated images are published to GitHub Container Registry after successful pipeline execution on the main branch.

```bash
docker pull ghcr.io/apelovv/junior-devops-project:latest
```

Images are tagged using both `latest` and the corresponding Git commit SHA.

### Environment Configuration

```bash
cp .env.example .env
docker compose up -d --build --wait --scale app=3
```

Configuration can be updated without rebuilding the application image:

```bash
docker compose up -d --no-build --wait --scale app=3
```

### Current Limitations

- Infrastructure runs on a single host.
- TLS termination is not yet configured.
- The vulnerability gate blocks fixable HIGH and CRITICAL application image vulnerabilities.
- Cloud deployment and centralized monitoring are planned for subsequent project stages.
- Container tags and GitHub Actions version tags are not yet pinned to immutable digests or commit SHAs.
