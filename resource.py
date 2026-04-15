def calculate_resource_stress(fishing_intensity: float, sand_mining: float) -> dict:
    stress = (fishing_intensity * 0.6) + (sand_mining * 0.4)
    
    if fishing_intensity > 0.7:
        action = "ENFORCE NO-TAKE ZONE"
    elif fishing_intensity > 0.4:
        action = "REDUCE QUOTA BY 30%"
    else:
        action = "STABLE"
        
    return {
        "score": round(min(1.0, stress), 2), 
        "quota_action": action
    }