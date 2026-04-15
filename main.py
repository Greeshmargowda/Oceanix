from fastapi import FastAPI, WebSocket, WebSocketDisconnect, File, UploadFile, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import asyncio
import os
import time


import os
import time
from dotenv import load_dotenv
import google.generativeai as genai

# Load variables from the .env file
load_dotenv()

# Get the key and configure Gemini explicitly
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("🚨 WARNING: GEMINI_API_KEY not found! Check your .env file.")

genai.configure(api_key=api_key)


from database import load_db, save_db, DEFAULT_STATE
from engine import run_yolo, calculate_telemetry, calculate_reef_health

app = FastAPI(title="OCEANIX API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "..", "frontend", "templates"))

# ════════ PAGE ROUTES ════════
@app.get("/")
async def serve_home(request: Request): return templates.TemplateResponse("home.html", {"request": request, "active_tab": "home"})
@app.get("/dashboard")
async def serve_dashboard(request: Request): return templates.TemplateResponse("dashboard.html", {"request": request, "active_tab": "dashboard"})
@app.get("/map")
async def serve_map(request: Request): return templates.TemplateResponse("map.html", {"request": request, "active_tab": "map"})
@app.get("/survey")
async def serve_survey(request: Request): return templates.TemplateResponse("survey.html", {"request": request, "active_tab": "survey"})
@app.get("/portfolio")
async def serve_portfolio(request: Request): return templates.TemplateResponse("portfolio.html", {"request": request, "active_tab": "portfolio"})
@app.get("/market")
async def serve_market(request: Request): return templates.TemplateResponse("market.html", {"request": request, "active_tab": "market"})
@app.get("/citizen")
async def serve_citizen(request: Request): return templates.TemplateResponse("citizen.html", {"request": request, "active_tab": "citizen"})
@app.get("/myconet")
async def serve_myconet(request: Request): return templates.TemplateResponse("myconet.html", {"request": request, "active_tab": "myconet"})
@app.get("/terminal")
async def serve_terminal(request: Request): return templates.TemplateResponse("terminal.html", {"request": request, "active_tab": "terminal"})
@app.get("/whitepaper")
async def serve_whitepaper(request: Request): return templates.TemplateResponse("docs.html", {"request": request, "active_tab": "whitepaper"})

# ════════ LIVE WEBSOCKET ════════
@app.websocket("/ws/telemetry")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            try:
                db = load_db()
                if db["sim"]["yolo_detections"] > 0:
                    db["sim"]["yolo_detections"] = max(0, db["sim"]["yolo_detections"] - 0.5)
                    save_db(db)

                metrics = calculate_telemetry(db["sim"])
                payload = {"timestamp": time.strftime("%H:%M:%S"), "metrics": metrics, "sim_state": db["sim"]}
                await websocket.send_json(payload)
                await asyncio.sleep(2)
            except Exception as e:
                if "1001" in str(e) or "1006" in str(e) or "closed" in str(e):
                    break
                await asyncio.sleep(2)
    except WebSocketDisconnect:
        pass


# ════════ SIMULATOR API ════════
@app.post("/api/update_sim")
async def update_sim(data: dict):
    db = load_db()
    for key, value in data.items(): 
        db["sim"][key] = value
    save_db(db)
    return {"status": "success"}

@app.post("/api/reset_sim")
async def reset_sim():
    db = load_db()
    db["sim"] = DEFAULT_STATE["sim"].copy()
    save_db(db)
    return {"status": "success", "state": db["sim"]}


# ════════ AI & CORAL CREDIT API ════════
@app.post("/api/citizen_upload")
async def citizen_upload(image: UploadFile = File(...)):
    db = load_db()
    image_bytes = await image.read()
    detections = run_yolo(image_bytes)
    db["sim"]["yolo_detections"] += (detections * 3.0)
    save_db(db)
    return {"time": time.strftime("%H:%M:%S"), "filename": image.filename, "objects_found": detections}

@app.post("/api/survey_upload")
async def survey_upload(image: UploadFile = File(None)):
    db = load_db()
    threats = 0
    if image and image.filename != "":
        image_bytes = await image.read()
        threats = run_yolo(image_bytes)
    analysis = calculate_reef_health(threats)
    db["portfolio"]["pending_credits"] = analysis["credits"]
    db["portfolio"]["current_rhs"] = analysis["rhs"]
    save_db(db)
    return analysis

@app.post("/api/mint")
async def mint_credits(data: dict):
    db = load_db()
    credits_to_mint = db["portfolio"]["pending_credits"]
    if credits_to_mint <= 0: return {"status": "error", "message": "No pending credits"}
    db["portfolio"]["credits"] += credits_to_mint
    db["portfolio"]["earnings"] += (credits_to_mint * 15)
    db["portfolio"]["surveys"] += 1
    db["portfolio"]["logs"].insert(0, {
        "reef": data.get("reef_name", "Unknown Reef"), "rhs": db["portfolio"]["current_rhs"],
        "delta": f"+{int(credits_to_mint/2)}", "credits": f"{credits_to_mint:.1f}", "status": "Minted"
    })
    db["portfolio"]["pending_credits"] = 0.0
    save_db(db)
    return {"status": "success"}

@app.get("/api/portfolio")
async def get_portfolio():
    return load_db()["portfolio"]


# ════════ EXECUTIVE REPORT GENERATOR ════════

@app.get("/api/generate_report")
async def generate_report():
    db = load_db()
    metrics = calculate_telemetry(db["sim"])
    
    # 1. Build a strict prompt for Gemini to format it as a formal report
    prompt = f"""
    Write a formal, 3-paragraph executive summary report for the OCEANIX Marine Intelligence Platform.
    Do not use markdown formatting (no bolding or asterisks), just return 3 clean paragraphs of text.
    
    Current Live Telemetry:
    - System Resilience: {metrics['res']}/1.0
    - Pollution Level: {metrics['poll']}/1.0
    - Biodiversity Score: {metrics['bio']}/1.0
    - Active Oil Spill: {'YES - CRITICAL' if db['sim']['spill'] else 'No'}
    - Projected Daily Economic Loss: ${metrics['loss']:,}
    - Overall Status: {metrics['status']}
    
    Paragraph 1: A brief overview of the current system resilience and financial risk.
    Paragraph 2: An analysis of the specific threats (pollution, biodiversity, spills).
    Paragraph 3: Recommended tactical actions for the command center.
    """
    
    try:
        import google.generativeai as genai
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        report_text = response.text
    except Exception as e:
        report_text = f"Error generating report. Please check the Gemini API connection. Details: {e}"
        
    return {
        "report": report_text, 
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC")
    }


# ════════ LLM CHATBOT (ENHANCED HARDCODED LOGIC - NO EMOJIS) ════════

class ChatMessage(BaseModel):
    message: str

@app.post("/api/chat")
async def chat_bot(chat: ChatMessage):
    db = load_db()
    msg = chat.message.lower().strip()
    metrics = calculate_telemetry(db["sim"])
    
    # Helper to detect if the user is asking for a definition
    is_question = any(q in msg for q in ["what is", "what's", "define", "meaning", "explain"])
    
    # 0. Definitions (Intercepts questions before giving live status)
    if is_question and "sitrep" in msg:
        reply = "**SITREP (Situation Report):** A real-time summary of the ecosystem's health. It aggregates data from all Multi-Agent nodes to provide the Global System Resilience score, economic loss projections, and current threat status."
        
    elif is_question and "spill" in msg:
        reply = "**Spill (Contamination Event):** An environmental hazard, such as an oil slick or chemical leak. Spills drastically lower the resilience score and automatically trigger the deployment of ASV Drones or MycoNet bioremediation mats."

    # 1. Status / Sitrep
    elif "status" in msg or "sitrep" in msg: 
        reply = (
            f"**System Resilience:** {metrics['res']}/1.0\n"
            f"**Projected Daily Loss:** ${metrics['loss']:,}\n"
            f"**Marine Status:** {metrics['status']}"
        )
    
    # 2. Spills / Oil
    elif "spill" in msg or "oil" in msg or "contamination" in msg: 
        if db["sim"]["spill"]:
            reply = "**CRITICAL ALERT:** Active oil spill detected. Autonomous containment drones are actively tracking the perimeter."
        else:
            reply = "**Clear:** No active oil spills detected in the monitored sectors."
            
    # 3. Credits / Wallet / Market
    elif "credit" in msg or "wallet" in msg or "market" in msg or "balance" in msg:
        pending = db["portfolio"]["pending_credits"]
        minted = db["portfolio"]["credits"]
        reply = f"**Wallet Status:** You currently have **{minted}** minted CoralCredits.\n"
        if pending > 0:
            reply += f"*(You also have {pending} pending credits ready to mint on the Survey page!)*"
        else:
            reply += "Upload verified reef surveys to earn more."
            
    # 4. Drones / Swarm / Fleet
    elif "drone" in msg or "swarm" in msg or "fleet" in msg:
        reply = "**ASV Fleet:** Autonomous Surface Vehicles are currently tracking map coordinates. They automatically deploy from the Command Node when a 'Systemic Collapse' or spill is detected."
        
    # 5. YOLO / AI / Computer Vision
    elif "yolo" in msg or "ai" in msg or "vision" in msg:
        reply = "**AI Engine:** OCEANIX utilizes a custom YOLOv8 model for real-time threat detection (plastic waste, bleaching, illegal vessels). Navigate to the Citizen or Survey tabs to test it."
        
    # 6. Help / Greetings
    elif "help" in msg or "hi" in msg or "hello" in msg or "hey" in msg:
        reply = (
            "**OCEANIX Copilot Online.** Here is what you can ask me:\n\n"
            "• **'Sitrep'** or **'Status'**: Get live resilience metrics.\n"
            "• **'Spill'**: Check for critical contamination events.\n"
            "• **'What is a Sitrep?'** / **'What is a Spill?'**: Learn platform terminology.\n"
            "• **'Credits'**: Check your CoralCredit wallet balance.\n"
            "• **'Drones'**: Check the autonomous fleet status.\n"
            "• **'YOLO'**: Learn about the AI verification engine."
        )
        
    # 7. Default Fallback
    else: 
        reply = "I am the OCEANIX Copilot. I didn't quite catch that. Try asking for a **'sitrep'**, check for a **'spill'**, or type **'help'** for a list of available commands."
        
    return {"response": reply}