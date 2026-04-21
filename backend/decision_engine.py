def decide_strategy(context: dict) -> str:
    """
    Determines the recommendation strategy before AI is used.
    
    Context dictionary structure:
    {
        "craving": str,
        "mood": str,
        "time_of_day": str, # "morning", "afternoon", "evening", "late_night"
        "available_time": int # in minutes
    }
    """
    if context.get("available_time", 60) < 20:
        return "quick_healthy"
    
    if context.get("mood") in ["stressed", "sad", "anxious"]:
        return "comfort_healthy"
        
    if context.get("time_of_day") == "late_night":
        return "light_snack"
        
    if context.get("time_of_day") == "morning":
        return "energy_boost"
        
    return "balanced_meal"
