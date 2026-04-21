def generate_insight(context: dict, strategy: str) -> str:
    """
    Tracks patterns and generates insights based on the current context.
    In a full production app, this would query a database of past user logs.
    For this prototype, it infers an insight from the immediate context.
    """
    mood = context.get("mood", "").lower()
    time_of_day = context.get("time_of_day", "")
    craving = context.get("craving", "").lower()
    
    if mood in ["stressed", "anxious"] and "sweet" in craving:
        return "Insight: You tend to crave sweets when stressed. This is a common physiological response seeking quick dopamine."
        
    if time_of_day == "late_night" and "sweet" in craving:
        return "Insight: Late-night sugar cravings often disrupt sleep quality. Opting for a light, low-sugar snack is a great improvement!"
        
    if time_of_day == "late_night":
        return "Insight: Late-night snacking is often driven by boredom rather than true hunger."
        
    if mood == "tired" and strategy == "energy_boost":
        return "Insight: When you're feeling tired, your body often asks for quick carbs. Complex carbs and hydration are a better long-term fix."
        
    if context.get("available_time", 60) < 15:
        return "Insight: Having limited time often leads to fast-food choices. Planning quick, healthy meals is a great habit!"
        
    return "Insight: Being mindful of your context (mood and time) is the first step to building healthier habits."
