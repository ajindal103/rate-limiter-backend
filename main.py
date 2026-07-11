from fastapi import FastAPI

app = FastAPI(
    title="FlowGuard API",
    description="Production-inspired rate limiting platform backend",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to FlowGuard!"
    }