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
- [ ] CI/CD pipeline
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
curl http://127.0.0.1:8000/health
```

### API documentation

http://127.0.0.1:8000/docs

### View application logs

```bash
docker compose logs -f app
```
