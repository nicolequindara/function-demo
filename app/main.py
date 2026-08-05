from fastapi import FastAPI

app = FastAPI(
    title="function-demo",
    description="A demo FastAPI project.",
    version="0.1.0",
)


@app.get("/")
def read_root():
    return {"message": "Hello, world!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
