from backend.decision_engine import decide_strategy
from backend.gemini_service import get_fallback_response

def test_strategy_quick_meal():
    context = {"available_time": 10, "mood": "tired"}
    assert decide_strategy(context) == "quick_healthy"

def test_strategy_comfort():
    context = {"available_time": 45, "mood": "stressed"}
    assert decide_strategy(context) == "comfort_healthy"

def test_strategy_late_night():
    context = {"available_time": 60, "mood": "happy", "time_of_day": "late_night"}
    assert decide_strategy(context) == "light_snack"

def test_strategy_default():
    context = {"available_time": 60, "mood": "happy", "time_of_day": "afternoon"}
    assert decide_strategy(context) == "balanced_meal"

def test_fallback_sweet():
    res = get_fallback_response("chocolate cake", "comfort_healthy")
    assert "sweet" in get_fallback_response("chocolate cake", "comfort_healthy")['reasoning'].lower() or "sweet" in str(res) or "chocolate" in str(res).lower()

def test_fallback_salty():
    res = get_fallback_response("pizza and chips", "quick_healthy")
    assert "salty" in str(res).lower() or "crunch" in str(res).lower() or "snack" in str(res).lower()
