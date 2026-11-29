
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="CAREERPILOT AI API",
    description="Adaptive Career Intelligence Platform",
    version="1.0.0"
)

# Allow communication with React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CAREERPILOT AI Backend",
        "status": "Running",
        "platform": "Adaptive Career Intelligence Platform"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "backend": "CAREERPILOT AI",
        "message": "Backend is working successfully"
    }
