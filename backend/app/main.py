from fastapi import FastAPI

app = FastAPI(
    title="AI Reliability Dashboard",
    description="Backend API for evaluating and monitoring AI/LLM outputs.",
    version="0.1.0",
)

@app.get("/health")
def health_check():
    return {"status": "ok"}
