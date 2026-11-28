from fastapi import FastAPI

app = FastAPI(
    title="InferFlow",
    description="Distributed ML Inference & MLOps Platform",
    version="0.1.0",
)


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "inferflow-api",
    }