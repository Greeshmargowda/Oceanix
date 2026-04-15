def monitor_toxicity(riverine_influx: float) -> dict:
    metals_ppm = round((riverine_influx * 45.0) + 12.5, 2)
    status = "CRITICAL TOXICITY" if metals_ppm > 40 else ("ELEVATED" if metals_ppm > 25 else "NOMINAL")
    
    return {
        "heavy_metals_ppm": metals_ppm, 
        "toxicity_status": status
    }