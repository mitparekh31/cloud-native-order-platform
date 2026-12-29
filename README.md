# Cloud Native Order Platform

A microservices-based order management platform developed to practice real-world DevOps engineering, containerization, CI/CD automation and AWS cloud integration.

This project demonstrates application containerization, service communication, automated testing, Docker image publishing and secure AWS authentication using GitHub Actions and OIDC.

## Project Overview

The platform consists of four independent application services supported by PostgreSQL and Redis.

Each service is containerized using Docker and managed through Docker Compose.

### Application Services

| Service | Technology | Responsibility |
|---|---|---|
| Frontend | Nginx | Serves the frontend application |
| API Gateway | Python, Flask | Routes requests to backend services and handles caching |
| Order Service | Python, Flask | Creates and retrieves customer orders |
| Inventory Service | Python, Flask | Provides product inventory information |
| Database | PostgreSQL 17 | Stores order information |
| Cache | Redis 7 | Caches inventory responses |

## Architecture

```text
                  Client / Browser
                         |
                         v
                  Frontend (Nginx)
                    Port 8080
                         |
                         v
                   API Gateway
                    Port 5000
                    /       \
                   /         \
                  v           v
           Order Service   Inventory Service
                  |               |
                  v               v
              PostgreSQL         Redis
```

### Application Flow

1. The frontend communicates with the API Gateway.
2. The API Gateway forwards order requests to the Order Service.
3. The Order Service stores and retrieves orders from PostgreSQL.
4. Inventory requests are forwarded to the Inventory Service.
5. Redis caches inventory responses for faster subsequent requests.
6. Docker Compose manages communication between the containers.

## Technology Stack

### Application Development
- Python 3.12
- Flask
- Gunicorn
- Nginx
- PostgreSQL 17
- Redis 7

### Containerization
- Docker
- Docker Compose
- Multi-stage Docker builds
- Docker volumes
- Docker networks
- Container health checks
- Non-root container execution
- CPU and memory limits

### CI/CD and Cloud
- Git
- GitHub
- GitHub Actions
- Docker Hub
- AWS
- Amazon Elastic Container Registry (ECR)
- AWS IAM
- GitHub OIDC

### Automated Testing
- Pytest
- Flask Test Client
- Mocking with unittest.mock and pytest monkeypatch

## Implemented DevOps Features

### 1. Docker Containerization

Created individual Dockerfiles for all four application services.

Implemented:
- Multi-stage Docker builds for Python services.
- Python dependency installation using wheel files.
- Lightweight Python base images.
- Non-root application users.
- `.dockerignore` configuration.
- Container port configuration.
- Production-oriented Gunicorn execution.

### 2. Docker Compose Orchestration

Configured Docker Compose to manage six containers.

Implemented:
- Frontend, API Gateway, Order Service and Inventory Service.
- PostgreSQL database integration.
- Redis cache integration.
- Dedicated frontend and backend networks.
- Internal backend network isolation.
- Persistent Docker volumes for PostgreSQL and Redis.
- Container health checks.
- Service startup dependencies.
- Automatic restart policies.
- CPU and memory resource limits.

Start the application:

```bash
docker compose up -d --build
```

Check container status:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

### 3. PostgreSQL Database Integration

Integrated PostgreSQL with the Order Service.

Implemented:
- Database connection using Psycopg.
- Order table initialization.
- Order creation.
- Order retrieval.
- Product and quantity validation.
- Database health checking.
- Persistent database storage through Docker volumes.

### 4. Redis Caching

Integrated Redis with the API Gateway using a cache-aside strategy.

Implemented:
- Inventory cache lookup.
- Cache MISS handling.
- Cache HIT handling.
- 60-second cache expiration.
- Cache invalidation.
- Redis error handling.

### 5. Automated Testing

Implemented automated tests using Pytest for the three Python services.

Current test coverage:

| Service | Test cases |
|---|---:|
| API Gateway | 5 |
| Order Service | 5 |
| Inventory Service | 2 |
| **Total** | **12** |

All 12 tests have successfully passed in Python 3.12 Docker containers.

Tests cover health endpoints, order validation, order operations, API forwarding, inventory responses, cache hits and service failure handling.

### 6. Docker Image Versioning and Publishing

Built and published four application images to Docker Hub and AWS ECR.

Application repositories:

```text
cloud-native-order-platform-api-gateway
cloud-native-order-platform-order-service
cloud-native-order-platform-inventory-service
cloud-native-order-platform-frontend
```

Implemented:
- Application image versioning.
- Docker Hub repositories.
- AWS ECR repositories.
- Versioned `v1.0.0` image tags.

### 7. GitHub Actions CI/CD

Created a GitHub Actions workflow for AWS OIDC authentication.

Successfully verified GitHub Actions authentication with AWS.

The complete automated testing and image publishing workflow is being developed.

### 8. Secure AWS Authentication Using OIDC

Configured GitHub Actions to authenticate with AWS without storing permanent AWS access keys.

Implemented:
- GitHub OIDC identity provider.
- Dedicated AWS IAM role.
- Repository and `main` branch-restricted trust policy.
- ECR-specific IAM permissions.
- Temporary AWS credentials.
- Successful GitHub Actions AWS identity verification.

## Project Directory Structure

```text
cloud-native-order-platform/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── database/
├── docker/
├── docs/
│
├── monitoring/
├── scripts/
│
├── services/
│   ├── api-gateway/
│   ├── frontend/
│   ├── inventory-service/
│   └── order-service/
│
├── terraform/
│
├── docker-compose.yml
└── README.md
```

## Future Enhancements

The following technologies and capabilities are planned but have not yet been implemented:

### Advanced CI/CD
- Complete automated test and image publishing pipeline.
- Automated Kubernetes deployments.
- Deployment strategies and rollback automation.

## Project Objectives

This project is being developed to gain practical experience with:

- Microservices architecture.
- Docker containerization.
- Docker Compose orchestration.
- Database and caching integration.
- Automated application testing.
- CI/CD pipeline development.
- AWS cloud services.
- Secure cloud authentication.
- Container image management.

## Author

**Meet Parekh**

GitHub: [@mitparekh31](https://github.com/mitparekh31)

---
