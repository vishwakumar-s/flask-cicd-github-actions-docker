# Flask CI/CD with GitHub Actions and Docker

This project demonstrates how to test a Flask application and deliver a versioned Docker image. Each image carries the Git commit SHA so a build can be traced back to its source.

## Pipeline

1. The [workflow](.github/workflows/ci-cd.yml) runs pytest on Python 3.12 for pull requests targeting main, pushes to main and manual runs.
2. After the tests pass, Docker builds the image and starts Gunicorn as a non-root user. The runner checks the JSON response from /health and removes the test container.
3. Only a push to main publishes the tested image to GitHub Container Registry (GHCR). The job uses the built-in GitHub token with package write permission. No Docker Hub password is required.

Delivery ends at the registry. Hosting the service on a cloud server is a separate step.

## Run locally on Windows

From the folder containing Dockerfile, open Command Prompt with Python 3.12 installed.

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m flask --app flaskr.app run --port 8000
```

Open [the demo](http://127.0.0.1:8000/). Stop it with Ctrl+C before using Docker on the same port.

## Run with Docker Desktop

```cmd
docker build -t flask-demo .
docker run --rm -p 127.0.0.1:8000:8000 flask-demo
```

In a second terminal, run `curl http://127.0.0.1:8000/health`. Expect `{"status":"ok"}`.

| Request | Response |
| --- | --- |
| GET / | Links to the demo endpoints |
| GET /health | Service status |
| GET /json/ | Sample JSON |
| GET /hello/Vishwa | Personalised greeting |
| GET /hello/random | Random greeting |
| GET /primes/5 | First five prime numbers |
| GET /primes/1001 | HTTP 400 because the limit is 1,000 |

## Verify delivery

Open **Actions** in GitHub and select the run for your commit. Check the test and container logs. After a successful push to main, look under **Packages** for the image tagged with the full commit SHA. If publishing fails with a permission error, check repository Actions policies and the package's repository access.

## Project background

This is a reimplementation of the routes in [mgrum/flask-example-cicd](https://github.com/mgrum/flask-example-cicd), the example identified by the supplied archive's setup.py. This version uses pure Python in place of the Cython extension, a new HTML template, a health endpoint, new tests and one GitHub Actions workflow in place of the example's four workflows.
