from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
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

@app.get("/")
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

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
