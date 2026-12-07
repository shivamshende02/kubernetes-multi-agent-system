
from fastapi import FastAPI

app = FastAPI(
    title="Multi-Agent Orchestrator",
    description="Main entry point for our multi-agent system",
    version="1.0"
)


@app.get("/health")
def health():
    return {
        "service": "orchestrator",
        "status": "running"
    }
