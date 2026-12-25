# Containerise a Python Web App with Docker

**Student:** Kiruthika K  
**Task:** Workora Cloud Computing – Task 4

## Objective
Build a Docker image for a small Python web app, run it in a container, and understand each Dockerfile instruction.

## App
This project uses Python's built-in `http.server` module to serve a simple HTML page on port 8000. It has no third-party Python dependencies.

## Project structure

```text
Workora_Task_4_Docker_Project/
├── app/
│   └── app.py
├── Dockerfile
├── .dockerignore
└── README.md
```

## Dockerfile explained line by line

```dockerfile
FROM python:3.12-slim
```
Uses the official lightweight Python 3.12 image as the base.

```dockerfile
WORKDIR /app
```
Sets `/app` as the working directory for later instructions and the running container.

```dockerfile
COPY app/app.py .
```
Copies `app/app.py` from the project folder into `/app` in the image.

```dockerfile
EXPOSE 8000
```
Documents that the app listens on container port 8000. Port publishing is still required to access it from the host.

```dockerfile
CMD ["python", "app.py"]
```
Runs the Python web server when a container starts.

## .dockerignore

The `.dockerignore` file excludes Python cache files, virtual environments, Git metadata and logs from the Docker build context. This keeps unnecessary files out of the build.

## Build and run

Open a terminal in the project root (the folder containing the Dockerfile):

```bash
docker build -t kiruthika-python-web .
docker run -d --name kiruthika-web -p 8000:8000 kiruthika-python-web
```

Open **http://localhost:8000** in a browser.

## Verify and manage the container

```bash
docker ps
docker logs kiruthika-web
docker stop kiruthika-web
docker rm kiruthika-web
```

- `docker ps` lists running containers.
- `docker logs` displays the app's output.
- `docker stop` stops the container.
- `docker rm` removes the stopped container.

## Result
The project files and run instructions are provided. Run the build and container commands on Docker Desktop or Play with Docker, then capture your own terminal and browser screenshots as proof. A successful build/run has **not** been claimed by this document.
