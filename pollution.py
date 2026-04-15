def calculate_pollution_score(detected_objects: float, is_oil_spill: bool, riverine_influx: float) -> dict:
    yolo_base = min(1.0, detected_objects / 15.0)
    score = (yolo_base * 0.4) + (riverine_influx * 0.6)
    
    if is_oil_spill: 
        score = 1.0
        
    return {
        "score": round(min(1.0, score), 2), 
        "microplastic_density": int(score * 1620)
    }