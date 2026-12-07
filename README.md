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
