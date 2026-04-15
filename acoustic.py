import random

def monitor_acoustic_signals(fishing_intensity: float) -> dict:
    noise_level = round(random.uniform(40.0, 60.0) + (fishing_intensity * 40), 1)
    dynamite = fishing_intensity > 0.6 and random.random() > 0.8
    
    if dynamite: 
        noise_level = 180.0
        
    return {
        "decibels": noise_level, 
        "dynamite_alert": dynamite, 
        "mammal_presence": "Dolphin Pod" if noise_level < 80 else "None"
    }