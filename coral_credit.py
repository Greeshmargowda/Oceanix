import random

# In-memory database for the hackathon
portfolio_state = {
    "my_credits": 47.5,
    "earnings": 712.5,
    "surveys": 18,
    "pending_credits": 0.0,
    "current_rhs": 0,
    "baseline_rhs": 0,
    "surveys_log": [
        {"reef": "Bangaram Atoll East", "rhs": 91, "delta": "+6", "credits": "12.0", "status": "Minted"},
        {"reef": "Netrani North Wall", "rhs": 72, "delta": "+11", "credits": "22.0", "status": "Minted"},
        {"reef": "Gulf Pinnacles", "rhs": 66, "delta": "+8", "credits": "16.0", "status": "Sold"}
    ]
}

def get_portfolio():
    return portfolio_state

def analyze_reef(yolo_threats: int):
    """
    Calculates Reef Health Score (RHS) based on real YOLO AI detections.
    More detections (trash, boats) = Lower RHS.
    """
    # Base health drops by 12 points for every threat object found by YOLO
    base_health = 92 - (yolo_threats * 12)
    base_health = max(10, min(100, base_health)) # Clamp between 10 and 100
    
    baseline = base_health - random.randint(2, 6)
    delta = base_health - baseline
    credits = round(delta * 2.0, 1)

    # Save to state awaiting user to click "Mint"
    portfolio_state["pending_credits"] = credits
    portfolio_state["current_rhs"] = base_health
    portfolio_state["baseline_rhs"] = baseline

    return {
        "rhs": base_health,
        "baseline": baseline,
        "delta": delta,
        "credits": credits,
        "yolo_objects_found": yolo_threats,
        "metrics": {
            "live_coral": max(10, 85 - (yolo_threats * 10)),
            "bleaching": min(90, 5 + (yolo_threats * 5)),
            "plastic_waste": min(100, yolo_threats * 15)
        }
    }

def mint_credits(reef_name: str):
    """Mints the pending credits to the user's portfolio."""
    credits_to_mint = portfolio_state["pending_credits"]
    
    if credits_to_mint <= 0:
        return False, "No credits pending"

    # Update Portfolio
    portfolio_state["my_credits"] += credits_to_mint
    portfolio_state["earnings"] += credits_to_mint * 15 # Assuming $15 per credit
    portfolio_state["surveys"] += 1

    # Log Survey
    portfolio_state["surveys_log"].insert(0, {
        "reef": reef_name,
        "rhs": portfolio_state["current_rhs"],
        "delta": f"+{int(credits_to_mint/2)}",
        "credits": f"{credits_to_mint:.1f}",
        "status": "Minted"
    })

    # Reset pending
    portfolio_state["pending_credits"] = 0.0

    return True, portfolio_state