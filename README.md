# Week 4 – DevOps Capstone: Flask CI/CD with Kubernetes Monitoring

## 1. Project Overview

This project implements an end-to-end DevOps pipeline for a Flask application using GitHub Actions, Docker, Kubernetes, Helm, Prometheus, and Grafana.

The pipeline automates code validation, Docker image creation, image publishing, and deployment to a Minikube Kubernetes cluster. Prometheus collects application metrics, while Grafana visualizes application health.

## 2. Architecture

```mermaid
flowchart TD
    A[Developer pushes code to GitHub] --> B[GitHub Actions CI]
    B --> C[Lint and Tests]
    C --> D[Build Docker Image]
    D --> E[Push Image to Docker Hub]
    E --> F[Self-hosted GitHub Actions Runner]
    F --> G[Deploy using Helm]
    G --> H[Minikube Kubernetes Cluster]
    H --> I[Flask Application]
    H --> J[PostgreSQL]
    I --> K[Prometheus Metrics]
    K --> L[Prometheus]
    L --> M[Grafana Dashboard]
    L --> N[Alert Rules]
```

## 3. Technologies Used

- Python and Flask
- PostgreSQL
- Docker and Docker Compose
- Git and GitHub
- GitHub Actions
- Docker Hub
- Kubernetes and Minikube
- Helm
- Prometheus
- Grafana

## 4. Application Features

- Flask REST API for Todo operations.
- PostgreSQL database integration.
- Health endpoint: `/health`
- Prometheus metrics endpoint: `/metrics`
- HTTP request count and request duration metrics.
- Dockerized application with a multi-stage Dockerfile.
- Kubernetes deployment with two Flask replicas.
- Persistent storage for PostgreSQL.

## 5. CI/CD Pipeline

The GitHub Actions workflow is defined in `.github/workflows/ci-cd.yml`.

### Continuous Integration (CI)

On pull requests and pushes to the main branch, the pipeline:

1. Checks out the source code.
2. Sets up Python 3.10.
3. Installs dependencies.
4. Runs Flake8 lint checks.
5. Runs Pytest.
6. Builds the Docker image.
7. Pushes the image to Docker Hub on pushes to `main`, tagged with the commit SHA.

### Continuous Deployment (CD)

After successful CI on the main branch:

1. A self-hosted GitHub Actions runner connects to the local Minikube cluster.
2. The workflow verifies Kubernetes connectivity.
3. Helm upgrades or installs the application.
4. Kubernetes deploys the new Docker image.

## 6. Kubernetes Deployment

The Kubernetes resources are managed using the Helm chart in `week4-chart/`.

The deployment includes:

- Flask application – 2 replicas.
- PostgreSQL – database deployment and persistent volume claim.
- Prometheus – metrics collection.
- Grafana – monitoring dashboard.
- ConfigMaps and Kubernetes Secrets for configuration.

### Check cluster resources

```bash
kubectl get nodes
kubectl get pods -n week4
kubectl get deployments -n week4
helm list -n week4
```

### Access the Flask application

```bash
kubectl port-forward service/week4-flask 8084:80 -n week4
```

Open `http://localhost:8084/health`.

### Access Prometheus

```bash
kubectl port-forward service/week4-prometheus 9090:9090 -n week4
```

Open `http://localhost:9090`.

### Access Grafana

```bash
kubectl port-forward service/week4-grafana 3000:3000 -n week4
```

Open `http://localhost:3000`.

Demo login:
- Username: `admin`
- Password: `admin`

These are demonstration credentials. Change them before using the setup beyond a local demo.

## 7. Prometheus Monitoring and Alerts

Prometheus scrapes application metrics from the Flask `/metrics` endpoint every 15 seconds.

Metrics include:

- `flask_http_requests_total` – HTTP request count.
- `flask_http_request_duration_seconds` – request duration.
- `process_cpu_seconds_total` – process CPU usage.
- `process_resident_memory_bytes` – process memory usage.

Configured alert rules:

- **FlaskApplicationDown:** triggers when the Flask application target is unavailable for one minute.
- **HighFlaskErrorRate:** triggers when HTTP 5xx errors are detected for one minute.

## 8. Grafana Dashboard

The provisioned Grafana dashboard contains four panels:

1. HTTP Requests per Second.
2. HTTP 5xx Errors per Second.
3. Application CPU Usage.
4. Application Memory Usage.

Grafana uses Prometheus as its data source.

## 9. Local Setup

Prerequisites:

- Docker Desktop
- Git
- Python 3.10
- kubectl
- Minikube
- Helm

Clone the repository:

```bash
git clone https://github.com/Adhithya20/Week-4-DevOps-Capstone.git
cd Week-4-DevOps-Capstone
```

Install Python dependencies and run tests:

```bash
pip install -r requirements.txt
python -m flake8 app tests run.py
python -m pytest -v
```

Start the Minikube cluster:

```bash
minikube start --driver=docker --cpus=2 --memory=2048
```

Create the database secret in the `week4` namespace before deploying, using your own demo credentials:

```bash
kubectl create namespace week4
kubectl create secret generic week4-db-secret \
  --from-literal=POSTGRES_USER=postgres \
  --from-literal=POSTGRES_PASSWORD='<YOUR_DB_PASSWORD>' \
  -n week4
```

Deploy using Helm:

```bash
helm upgrade --install week4 ./week4-chart -n week4
```

For automated deployment, configure the Docker Hub GitHub repository secrets and the self-hosted runner with access to the Minikube cluster.

## 10. Repository Structure

```text
Week-4-DevOps-Capstone/
├── app/
├── tests/
├── week4-chart/
│   ├── templates/
│   └── values.yaml
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── run.py
└── README.md
```

## 11. Project Verification

The following checks were completed:

- Python lint checks passed.
- All four application tests passed.
- Docker image successfully built and pushed to Docker Hub.
- GitHub Actions CI/CD workflow completed successfully.
- Helm deployment completed successfully.
- Two Flask replicas running in Minikube.
- PostgreSQL, Prometheus, and Grafana pods running.
- Prometheus successfully scraping Flask metrics.
- Grafana dashboard displaying all four monitoring panels.

## 12. Conclusion

This capstone demonstrates an automated DevOps workflow from source-code changes to Kubernetes deployment, with application monitoring and alerting using Prometheus and Grafana.