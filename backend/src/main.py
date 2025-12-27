from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from src.config import PROJECT_NAME, VERSION, DEBUG
from src.api.content_routes import router as content_router
from src.api.simulation_routes import router as simulation_router
from src.api.progress_routes import router as progress_router
from src.api.ai_routes import router as ai_router
from src.api.vlas_routes import router as vlas_router

app = FastAPI(
    title=PROJECT_NAME,
    version=VERSION,
    debug=DEBUG,
    description="Backend API for AI Robotics Textbook"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(content_router, prefix="/api/v1", tags=["content"])
app.include_router(simulation_router, prefix="/api/v1", tags=["simulations"])
app.include_router(progress_router, prefix="/api/v1", tags=["progress"])
app.include_router(ai_router, prefix="/api/v1", tags=["ai"])
app.include_router(vlas_router, prefix="/api/v1", tags=["vlas"])

@app.get("/")
def read_root():
    return {"message": "AI Robotics Textbook Backend API", "version": VERSION}

@app.get("/health")
def health_check():
    return {"status": "healthy", "version": VERSION}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)