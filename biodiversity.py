def calculate_biodiversity(pollution_score: float, temp: float, ph_level: float, sand_mining: float) -> dict:
    temp_stress = max(0.0, (temp - 27.0) / 5.0)
    ph_stress = max(0.0, (8.1 - ph_level) / 0.5)
    
    total_stress = (0.3 * pollution_score) + (0.3 * temp_stress) + (0.2 * ph_stress) + (0.2 * sand_mining)
    bio_score = max(0.0, 1.0 - total_stress)
    
    return {
        "bio_score": round(bio_score, 2), 
        "coral_vitality": f"{round(bio_score * 100)}%"
    }