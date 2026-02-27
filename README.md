# Flask Login App with Kubernetes & CI/CD

This is a simple Flask-based login application, containerized using Docker, instrumented for deployment on Kubernetes, and fully automated with a GitHub Actions CI/CD pipeline.

## Project Structure

- `app.py`: The main Flask application logic containing login, welcome, and logout routes.
- `requirements.txt`: Python dependencies (`Flask`, `gunicorn`).
- `Dockerfile`: Instructions for building the Docker image for the Flask app.
- `k8s/`: Contains Kubernetes deployment manifestations.
  - `deployment.yml`: Defines the Kubernetes Deployment for the app (replicas, image, resources).
  - `service.yml`: Defines the Kubernetes ClusterIP Service for internally routing traffic to pods.
- `.github/workflows/cicd.yml`: GitHub Actions workflow that builds the Docker image and updates the Kubernetes manifest upon pushing to the `main` branch.

## 1. Local Development

### Prerequisites
- Python 3.12+

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/Aditya-das-4707-e/flask-login-app.git
   cd flask-login-app
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application locally:
   ```bash
   flask run
   ```
4. Access the app at `http://localhost:5000`

## 2. Docker

You can build and run this application purely with Docker.

### Build the Image
```bash
docker build -t flask-login-app .
```

### Run the Container
```bash
docker run -p 5000:5000 flask-login-app
```

## 3. Kubernetes Deployment

The application is configured to run smoothly on a Kubernetes cluster. 

The manifests in the `k8s/` directory will:
1. Deploy 2 replicas of the Flask application using Gunicorn.
2. Expose the deployment internally on port 80 routing to container port 5000.

### Apply the Manifests
Make sure you have a running Kubernetes cluster and `kubectl` configured.
```bash
kubectl apply -f k8s/deployment.yml
kubectl apply -f k8s/service.yml
```

### Check Status
```bash
kubectl get pods
kubectl get svc flask-login-service
```

## 4. CI/CD Pipeline (GitHub Actions)

This repository includes a continuous integration and continuous deployment pipeline using GitHub Actions.

### Workflow: `.github/workflows/cicd.yml`
Whenever a push is made to the `main` branch:
1. The GitHub Action runner checks out the code.
2. It tracks the Git commit SHA to use as the Docker image tag.
3. It builds a new Docker image (`your-docker-username/flask-login-app:<commit-sha>`) and pushes it to Docker Hub.
4. It dynamically finds the `k8s/deployment.yml` manifest, updates the container image tag to the newly built image, and commits the updated manifest back to the repository automatically.

### Secrets Configuration Required
To make the CI/CD pipeline work, you need to configure the following standard Repository Secrets in your GitHub project settings (`Settings` -> `Secrets and variables` -> `Actions`):
- `DOCKER_USERNAME`: Your Docker Hub username (e.g., `aditya81888`)
- `DOCKER_PASSWORD`: Your Docker Hub personal access token or password.
