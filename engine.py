import random
import io
import traceback
from PIL import Image

# --- ATTEMPT TO IMPORT CUSTOM AGENTS ---
try:
    from backend.agents.pollution import calculate_pollution_score
    from backend.agents.biodiversity import calculate_biodiversity
    from backend.agents.resource import calculate_resource_stress
    from backend.agents.acoustic import monitor_acoustic_signals
    from backend.agents.shipbreaking import monitor_toxicity
    from backend.agents.economics import calculate_economic_impact
    from backend.agents.harmony import evaluate_system
    AGENTS_LOADED = True
except ImportError:
    AGENTS_LOADED = False

# --- LOAD YOLO ---
try:
    from ultralytics import YOLO
    model = YOLO("yolov8n.pt")
except Exception:
    model = None

def run_yolo(image_bytes: bytes) -> int:
    if not model: return random.randint(1, 5) 
    try:
        image = Image.open(io.BytesIO(image_bytes))
        results = model(image)
        detected_count = 0
        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                if cls_id in [8, 39]: # 8=boat, 39=bottle
                    detected_count += 1
        if detected_count == 0 and len(results[0].boxes) > 0:
            detected_count = len(results[0].boxes)
        return detected_count
    except Exception as e:
        print(f"YOLO Error: {e}")
        return 0

def calculate_telemetry(sim_state: dict) -> dict:
    """
    Bulletproof Telemetry Calculator.
    Tries your custom agents first. If they fail or return unexpected formats,
    it falls back to the native mathematical engine so the UI NEVER breaks.
    """
    # 1. Extract raw values from sliders
    river = float(sim_state.get("river", 0.2))
    fishing = float(sim_state.get("fishing", 0.3))
    temp = float(sim_state.get("temp", 28.5))
    spill = bool(sim_state.get("spill", False))
    yolo_hits = float(sim_state.get("yolo_detections", 0.0))

    # 2. Native Fallback Math (Guarantees the sliders always work)
    base_stress = (river * 0.3) + (fishing * 0.3) + max(0, (temp - 28.0) * 0.05) + (yolo_hits * 0.05)
    if spill: base_stress += 0.8

    resilience = max(0.1, 1.0 - base_stress)
    pollution = 1.0 if spill else min(1.0, (river * 0.8) + (yolo_hits * 0.1))
    bio = max(0.1, 1.0 - (base_stress * 0.8))
    loss = int((1.0 - resilience) * 500000)
    carbon = int(pollution * 12500)

    # 3. Try to override with your custom agent scripts
    if AGENTS_LOADED:
        try:
            poll_data = calculate_pollution_score(yolo_hits, spill, river)
            bio_data = calculate_biodiversity(poll_data.get("score", pollution) if isinstance(poll_data, dict) else pollution, temp, 8.0, 0.1) 
            res_data = calculate_resource_stress(fishing, 0.1)
            acoust_data = monitor_acoustic_signals(fishing)
            tox_data = monitor_toxicity(river)
            econ_data = calculate_economic_impact(bio_data.get("bio_score", bio) if isinstance(bio_data, dict) else bio, poll_data.get("score", pollution) if isinstance(poll_data, dict) else pollution)
            harmony_data = evaluate_system(poll_data, bio_data, res_data, acoust_data, tox_data)
            
            # Safely extract from your dicts if they exist
            if isinstance(harmony_data, dict) and "resilience" in harmony_data: resilience = harmony_data["resilience"]
            if isinstance(poll_data, dict) and "score" in poll_data: pollution = poll_data["score"]
            if isinstance(bio_data, dict) and "bio_score" in bio_data: bio = bio_data["bio_score"]
            if isinstance(econ_data, dict) and "daily_loss_usd" in econ_data: loss = econ_data["daily_loss_usd"]
            if isinstance(econ_data, dict) and "carbon_credits_at_risk" in econ_data: carbon = econ_data["carbon_credits_at_risk"]
            
        except Exception as e:
            print(f"⚠️ Agent Script Error (Using Fallback Math): {e}")

    # 4. Status and Alerts Generation
    if resilience < 0.4: status = "SYSTEMIC COLLAPSE"
    elif resilience < 0.7: status = "VULNERABLE SECTOR"
    else: status = "ECOSYSTEM RECOVERING"

    alerts = []
    if spill: alerts.append("CRITICAL: Oil spill detected.")
    if temp > 30: alerts.append("WARNING: Extreme thermal stress. Bleaching likely.")
    if fishing > 0.7: alerts.append("ALERT: Acoustic anomalies. Blast fishing suspected.")
    if yolo_hits > 5: alerts.append("YOLO: Severe localized pollution spike.")

    return {
        "res": round(float(resilience), 2),
        "poll": round(float(pollution), 2),
        "bio": round(float(bio), 2),
        "loss": int(loss),
        "carbon": int(carbon),
        "status": status,
        "alerts": alerts
    }

def calculate_reef_health(threats: int):
    base_health = 92 - (threats * 10)
    clamped_rhs = max(10, min(100, base_health))
    baseline = clamped_rhs - 4 - random.randint(0, 3)
    delta = clamped_rhs - baseline
    credits = round(delta * 2.0, 1)
    
    return {
        "rhs": clamped_rhs, "baseline": baseline, "delta": delta, "credits": credits, "threats": threats,
        "metrics": {
            "live_coral": max(10, 85 - (threats * 10)),
            "bleaching": min(90, 5 + (threats * 5)),
            "plastic_waste": min(100, threats * 20)
        }
    }