from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.eval_routes import router as eval_router

app = FastAPI(
    title="Auto-Evaluation Generator",
    description="Generate evaluation rubrics for voice AI agents",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(eval_router, prefix="/api/v1", tags=["evaluation"])


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "auto-eval-generator"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Auto-Evaluation Generator API",
        "version": "1.0.0",
        "docs": "/docs"
    }
