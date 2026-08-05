from fastapi import FastAPI

app = FastAPI(
    title="function-demo",
    description="A demo FastAPI project.",
    version="0.1.0",
)


@app.get(
    "/",
    tags=["root"],
    summary="Root endpoint",
    description="Returns a simple greeting to confirm the API is reachable.",
)
def read_root():
    return {"message": "Hello, world!"}


@app.get(
    "/health",
    tags=["health"],
    summary="Health check",
    description="Returns the service status. Used for liveness/readiness checks.",
)
def health_check():
    return {"status": "ok"}


@app.get(
    "/function",
    tags=["demo"],
    summary="Function demo endpoint",
    description="Returns a sample greeting demonstrating a basic route.",
)
def function_demo():
    return {"message": "Hello, function!"}