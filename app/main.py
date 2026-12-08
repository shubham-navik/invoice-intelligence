from fastapi import FastAPI

app = FastAPI(
    title="AI Invoice Intelligence",
    description="AI-powered invoice extraction and analysis",
    version="1.0.0"
)


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "invoice-intelligence"
    }