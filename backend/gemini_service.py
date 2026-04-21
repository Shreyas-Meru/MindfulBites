import os
import json
import random
import google.generativeai as genai
from pydantic import BaseModel, ValidationError

class GeminiOutput(BaseModel):
    meal_name: str
    estimated_prep_time: int
    health_score: int
    reasoning: str

FALLBACK_SUGGESTIONS = {
    "sweet": [
        {"meal_name": "Greek Yogurt with Berries and Honey", "estimated_prep_time": 5, "health_score": 90, "reasoning": "Satisfies sweet cravings with natural sugars and provides high protein and antioxidants."},
        {"meal_name": "Dark Chocolate (70%+) and Almonds", "estimated_prep_time": 1, "health_score": 85, "reasoning": "Rich in healthy fats and magnesium to boost mood and reduce stress."}
    ],
    "salty": [
        {"meal_name": "Roasted Makhana (Fox Nuts)", "estimated_prep_time": 10, "health_score": 95, "reasoning": "A crunchy, low-calorie Indian snack that is rich in protein and calcium."},
        {"meal_name": "Carrot Sticks with Hummus", "estimated_prep_time": 5, "health_score": 90, "reasoning": "Provides the satisfying crunch you crave along with healthy fiber and plant protein."}
    ],
    "quick_healthy": [
        {"meal_name": "Masala Oats", "estimated_prep_time": 10, "health_score": 88, "reasoning": "Quick, warm, and comforting with complex carbs for sustained energy."},
        {"meal_name": "Peanut Butter Banana Toast", "estimated_prep_time": 5, "health_score": 85, "reasoning": "Fast preparation with a good balance of healthy fats, protein, and potassium."}
    ]
}

def get_fallback_response(craving: str, strategy: str) -> dict:
    """Returns a predefined suggestion if Gemini API fails."""
    craving_lower = craving.lower()
    category = "quick_healthy" # default
    
    if "sweet" in craving_lower or "chocolate" in craving_lower or "ice cream" in craving_lower:
        category = "sweet"
    elif "salty" in craving_lower or "chips" in craving_lower or "pizza" in craving_lower:
        category = "salty"
        
    options = FALLBACK_SUGGESTIONS.get(category, FALLBACK_SUGGESTIONS["quick_healthy"])
    return random.choice(options)


async def generate_food_suggestion(context: dict, strategy: str) -> dict:
    """
    Calls Google Gemini to generate a personalized, context-aware food suggestion.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Warning: GEMINI_API_KEY not found. Using fallback logic.")
        return get_fallback_response(context['craving'], strategy)

    genai.configure(api_key=api_key)
    
    # We use a standard generative model. 
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = f"""
    You are a behavioral intelligence food assistant.
    The user is currently craving: {context['craving']}
    Their mood is: {context['mood']}
    Time of day: {context['time_of_day']}
    Available time to prepare/eat: {context['available_time']} minutes.
    
    Based on our decision engine, the recommended strategy is: {strategy}.
    
    Analyze why they might be craving {context['craving']} based on their mood ({context['mood']}).
    Provide ONE hyper-specific, highly actionable healthy alternative that fits the strategy ({strategy}) and their available time.
    DO NOT give generic advice. Provide a direct swap. Example: "Swap ice cream with greek yogurt + honey".
    
    Provide the response STRICTLY as a JSON object with the following schema:
    {{
        "meal_name": "string (name of the specific healthy swap, e.g., 'Greek Yogurt with Honey' instead of 'Yogurt')",
        "estimated_prep_time": "int (in minutes, must be <= available time)",
        "health_score": "int (0-100)",
        "reasoning": "string (Be sharp and specific. E.g., 'You crave sugar due to stress. This swap provides the exact same sweetness but adds protein to prevent a crash.')"
    }}
    """
    
    try:
        response = model.generate_content(prompt)
        # Parse the JSON response
        result = json.loads(response.text)
        
        # Validate against our Pydantic schema to ensure structure
        validated = GeminiOutput(**result)
        return validated.model_dump()
        
    except Exception as e:
        print(f"Gemini API Error: {e}. Falling back to predefined suggestions.")
        return get_fallback_response(context['craving'], strategy)
