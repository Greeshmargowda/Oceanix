def calculate_economic_impact(resilience_score: float, pollution_score: float) -> dict:
    damage_factor = 1.0 - resilience_score
    return {
        "daily_loss_usd": int(500000 * damage_factor),
        "carbon_credits_at_risk": int(pollution_score * 12500)
    }