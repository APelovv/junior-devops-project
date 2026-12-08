import socket

from fastapi import FastAPI

from app.config import APP_NAME, APP_ENV, APP_VERSION

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION
)


@app.get("/")
def home():
    return {"message": "Welcome to my DevOps project!"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/instance")
def instance():
    return {"hostname": socket.gethostname()}


@app.get("/info")
def info():
    return {
        "name": APP_NAME,
        "environment": APP_ENV,
        "version": APP_VERSION
    }
