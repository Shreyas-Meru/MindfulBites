import asyncio
import random
from datetime import datetime

async def calculate_available_minutes(user_id: str) -> int:
    """
    Simulated Google Calendar logic.
    In a real application, this would fetch events from Google Calendar API
    and calculate free time before the next meeting.
    """
    await asyncio.sleep(0.5)  # Simulate API latency
    return random.randint(10, 90)

def get_time_of_day() -> str:
    """
    Returns the general time of day based on current hour.
    """
    hour = datetime.now().hour
    if 5 <= hour < 12:
        return "morning"
    elif 12 <= hour < 17:
        return "afternoon"
    elif 17 <= hour < 22:
        return "evening"
    else:
        return "late_night"

def get_predictive_nudge() -> dict:
    """
    Simulates checking user history and returning a proactive nudge based on current time.
    """
    time_of_day = get_time_of_day()
    hour = datetime.now().hour
    
    if time_of_day == "late_night" or hour >= 22 or hour < 2:
        return {
            "active": True,
            "message": "It's late. You usually crave sweets right now. Want to intercept this with a high-protein Greek Yogurt bowl instead?",
            "suggested_craving": "sweet",
            "suggested_mood": "tired"
        }
    elif time_of_day == "afternoon" and 14 <= hour <= 16:
        return {
            "active": True,
            "message": "Afternoon slump? You usually grab coffee and a pastry now. Swap it for Apple slices & Peanut Butter for sustained energy.",
            "suggested_craving": "sugar",
            "suggested_mood": "tired"
        }
    else:
        return {
            "active": False,
            "message": "",
            "suggested_craving": "",
            "suggested_mood": ""
        }

async def build_context(craving: str, mood: str, user_id: str = "demo_user") -> dict:
    """
    Collects user input, time of day, and simulated available time.
    """
    time_of_day = get_time_of_day()
    available_time = await calculate_available_minutes(user_id)
    
    return {
        "craving": craving,
        "mood": mood.lower(),
        "time_of_day": time_of_day,
        "available_time": available_time
    }
