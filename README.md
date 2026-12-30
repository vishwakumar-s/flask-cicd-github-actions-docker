# CI/CD Pipeline using GitHub Actions and Docker

## Project Overview

I developed this project to gain practical experience in DevOps automation, containerization, and continuous integration and delivery.

The project automates the testing, building, validation, and publishing of a Dockerized Flask application using GitHub Actions.

## Technologies Used

- Python
- Flask
- Docker
- GitHub Actions
- GitHub Container Registry (GHCR)
- Pytest
- Gunicorn
- Git

## Key Features

- Automated CI/CD pipeline
- Docker-based application containerization
- Automated unit testing
- Container health checks
- Docker image versioning using Git commit SHA
- Automated Docker image publishing
- Non-root container execution

## CI/CD Pipeline Architecture

```mermaid
flowchart TD
    A[Developer Pushes Code] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Automated Testing]
    D --> E[Docker Image Build]
    E --> F[Container Health Check]
    F --> G[Publish Image to GHCR]
```

## Project Structure

```text
flask-cicd-github-actions-docker/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── flaskr/
│   ├── __init__.py
│   ├── app.py
│   └── templates/
│       └── demo.html
├── tests/
│   └── test_app.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## CI/CD Workflow

1. Developer pushes code to GitHub.
2. GitHub Actions automatically triggers the workflow.
3. Python dependencies are installed.
4. Automated tests are executed using Pytest.
5. Docker builds the application image.
6. The container starts and undergoes a health check.
7. Successful pushes to the main branch publish the image to GHCR.

## Installation and Execution

### 1. Clone the Repository

```cmd
git clone https://github.com/vishwakumar-s/flask-cicd-github-actions-docker.git
cd flask-cicd-github-actions-docker
```

### 2. Create a Virtual Environment

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```cmd
python -m pip install -r requirements-dev.txt
```

### 4. Run Automated Tests

```cmd
python -m pytest -q
```

### 5. Run the Application

```cmd
python -m flask --app flaskr.app run --port 8000
```

Access the application at http://localhost:8000

## Docker Implementation

Stop the local Flask server before running Docker.

### Build Docker Image

```cmd
docker build -t flask-demo .
```

### Run Docker Container

```cmd
docker run --rm -p 8000:8000 flask-demo
```

### Verify Application Health

```cmd
curl http://localhost:8000/health
```

Expected response

```json
{
  "status": "ok"
}
```

## Application Endpoints

| Endpoint | Description |
|----------|-------------|
| / | Application homepage |
| /health | Application health status |
| /json/ | JSON response |
| /hello/Vishwa | Personalized greeting |
| /hello/random | Random greeting |
| /primes/5 | Prime number generation |

## Key Learning Outcomes

Through this project, I gained hands-on experience in:

- Implementing CI/CD pipelines using GitHub Actions.
- Containerizing applications using Docker.
- Automating application testing and validation.
- Managing Docker images and container registries.
- Understanding continuous integration and delivery.
- Working with Git-based version control.

## Future Enhancements

- AWS EC2 deployment
- Infrastructure automation using Terraform
- Kubernetes orchestration
- Monitoring using Prometheus and Grafana
- Automated rollback mechanisms

## Acknowledgement

The Flask application is adapted from the
[original Flask example](https://github.com/mgrum/flask-example-cicd).

## Author

**Vishwakumar S**

AWS Cloud & DevOps Engineer | M.Sc Information Technology

GitHub: https://github.com/vishwakumar-s
