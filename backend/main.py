import os
import sys

# Ensure backend package can import its own modules when run via uvicorn from root
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv

from context_builder import build_context, get_predictive_nudge
from decision_engine import decide_strategy
from gemini_service import generate_food_suggestion
from insight_engine import generate_insight

# Load environment variables (like GEMINI_API_KEY)
load_dotenv()

app = FastAPI(title="MindfulBites API")

# Configure CORS for the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For demo purposes. In prod, specify the exact frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CravingRequest(BaseModel):
    craving: str
    mood: str

class RecommendationResponse(BaseModel):
    context: dict
    strategy: str
    suggestion: dict
    insight: str

class DashboardResponse(BaseModel):
    nudge: dict
    score: int
    history: list

@app.get("/api")
def read_root():
    return {"message": "Welcome to MindfulBites Decision Engine API"}

@app.get("/api/dashboard", response_model=DashboardResponse)
def get_dashboard():
    # Simulate fetching user history and score
    # In reality, this would query a database
    nudge = get_predictive_nudge()
    score = 85 # Mindful Score
    
    # Weekly progress history for the chart
    history = [
        {"name": "Mon", "score": 60},
        {"name": "Tue", "score": 65},
        {"name": "Wed", "score": 75},
        {"name": "Thu", "score": 70},
        {"name": "Fri", "score": 80},
        {"name": "Sat", "score": 85},
        {"name": "Sun", "score": 85},
    ]
    
    return DashboardResponse(nudge=nudge, score=score, history=history)

@app.post("/api/recommend", response_model=RecommendationResponse)
async def get_recommendation(request: CravingRequest):
    try:
        # 1. Build Context
        context = await build_context(craving=request.craving, mood=request.mood)
        
        # 2. Decision Engine determines strategy
        strategy = decide_strategy(context)
        
        # 3. Get AI Suggestion (or Fallback)
        suggestion = await generate_food_suggestion(context, strategy)
        
        # 4. Generate Insight
        insight = generate_insight(context, strategy)
        
        return RecommendationResponse(
            context=context,
            strategy=strategy,
            suggestion=suggestion,
            insight=insight
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Serve frontend static files if they exist
frontend_dist = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
if os.path.exists(frontend_dist):
    app.mount("/assets", StaticFiles(directory=os.path.join(frontend_dist, "assets")), name="assets")
    
    @app.get("/{full_path:path}")
    async def serve_frontend(full_path: str):
        if full_path.startswith("api/"):
            raise HTTPException(status_code=404, detail="Not Found")
        
        # Check if the requested file exists in dist
        file_path = os.path.join(frontend_dist, full_path)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            return FileResponse(file_path)
            
        # Fallback to index.html for React Router
        return FileResponse(os.path.join(frontend_dist, "index.html"))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
