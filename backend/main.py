from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Food Rescue System API",
    description="Backend service for food donation and NGO pickup flow",
    version="1.0.0"
)

# Allow frontend to talk to backend (adjust domains later)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # for dev only, restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check route
@app.get("/")
def root():
    return {
        "status": "running",
        "message": "Food Rescue System backend is live"
    }

# Example test route
@app.get("/ping")
def ping():
    return {"ping": "pong"}

# Future: include routers here
# from app.routes import auth, restaurant, ngo, admin
# app.include_router(auth.router, prefix="/auth", tags=["Auth"])
# app.include_router(restaurant.router, prefix="/restaurant", tags=["Restaurant"])
# app.include_router(ngo.router, prefix="/ngo", tags=["NGO"])
# app.include_router(admin.router, prefix="/admin", tags=["Admin"])
