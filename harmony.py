def evaluate_system(poll: dict, bio: dict, res: dict, acoust: dict, tox: dict) -> dict:
    tox_stress = min(1.0, tox["heavy_metals_ppm"] / 60.0)
    noise_stress = min(1.0, acoust["decibels"] / 150.0)
    
    resilience = (
        0.25 * (1.0 - poll["score"]) + 
        0.25 * bio["bio_score"] + 
        0.20 * (1.0 - res["score"]) + 
        0.15 * (1.0 - tox_stress) + 
        0.15 * (1.0 - noise_stress)
    )
    
    status = "ECOSYSTEM RECOVERING"
    if resilience < 0.40: 
        status = "SYSTEMIC COLLAPSE IMMINENT"
    elif resilience < 0.65: 
        status = "VULNERABLE SECTOR"
    
    alerts = []
    if tox["heavy_metals_ppm"] > 40.0: alerts.append("BIOHAZARD: Heavy metal plume expanding.")
    if acoust["dynamite_alert"]: alerts.append("ACOUSTIC EVENT: Suspected blast fishing.")
    if bio["bio_score"] < 0.5: alerts.append("BIOLOGY: Coral bleaching threshold exceeded.")
    if poll["score"] > 0.8: alerts.append("POLLUTION: Critical contamination detected.")
    
    return {
        "resilience": round(resilience, 2), 
        "status": status, 
        "alerts": alerts
    }