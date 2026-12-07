import socket

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to my DevOps project!"}


@app.get("/health")
def health():
    return {"status": "unhealthy"}


@app.get("/instance")
def instance():
    return {"hostname": socket.gethostname()}
