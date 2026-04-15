
<div align="center">

# BYTE BLAZERS  --  SW106


# 🌊 OCEANIX
**Decentralized Marine Intelligence & Autonomous Bioremediation Protocol**

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-00FFFF?style=for-the-badge&logo=yolo&logoColor=black)](https://ultralytics.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![Gemini](https://img.shields.io/badge/Gemini_2.5-8E75B2?style=for-the-badge&logo=googlebard&logoColor=white)](https://ai.google.dev/)

*Powered by Multi-Agent AI, Computer Vision, and Polygon Web3 Tokenomics.*

</div>

<br>

## 🚨 Problem Statement

### Create a technology driven solution to tackle pollution, biodiversity loss, and resources overuse in marine ecosystems


Our oceans face an existential threat from compounded localized disasters: plastic pollution, undocumented oil and chemical spills, coral bleaching, and Illegal, Unreported, and Unregulated (IUU) fishing. 

Currently, marine conservation suffers from three fatal flaws:
1. **Data Silos:** Telemetry data is delayed and highly fragmented across different governmental and NGO organizations.
2. **Lack of Immediate Action:** Once a spill or threat is identified, the logistical delay in deploying remediation allows irreversible ecosystem damage.
3. **Zero Economic Incentive:** Local coastal communities and fishermen bear the economic brunt of marine degradation but have no financial incentive or accessible tools to report or fix it.

---

## 💡 Proposed Solution
**OCEANIX** is a full-stack DePIN (Decentralized Physical Infrastructure Network) that transforms coastal communities into a real-time sensor network, backed by autonomous AI validation and immediate Web3 financial payouts. 

### Core Pillars of the Platform:
* 🧠 **Multi-Agent Telemetry Dashboard:** A live command center that aggregates data from 5 distinct AI nodes (Pollution, Biodiversity, Toxicity, Acoustic, and Resource). A master "Harmony" agent calculates a live **System Resilience Score (RHS)**.
* 📷 **Citizen Science via YOLOv8:** Fishermen and divers upload photos of marine threats. Our custom YOLOv8 model instantly detects anomalies (plastic waste, bleaching) and syncs the telemetry globally.
* 🍄 **MycoNet Fungal Bioremediation:** A low-tech, high-impact sub-system allowing fishermen to report oil spills via a feature-phone WhatsApp Bot. They are dispatched *Pleurotus ostreatus* mycelium mats to absorb hydrocarbons, completely decentralizing disaster response.
* 💰 **CoralCredits & Tokenomics:** Verified environmental data or remediation actions automatically trigger a smart contract via a Flask Oracle. ERC-20 tokens are minted on the Polygon network and bridged to the Toucan Protocol BCT pool, paying local communities real yield for ocean defense.
* 🤖 **OCEANIX Copilot:** A context-aware LLM assistant powered by Gemini 2.5 Flash that reads live dashboard telemetry to provide tactical Situation Reports (SITREPs) and guidance.

---

## 🛠 Tech Stack Used

**Frontend Ecosystem**
* **HTML5 & Vanilla JS:** Lightweight, lightning-fast DOM manipulation.
* **Tailwind CSS:** Custom-configured for a dark-mode, glassmorphism UI with deep ocean teals (`#00C9A7`) and blues (`#031D2B`).
* **Jinja2:** Server-side template rendering for dynamic routing.
* **Chart.js & Leaflet.js:** For real-time telemetry graphs and interactive geospatial coastal grids.

**Backend Engine**
* **Python 3.10+ & FastAPI:** High-performance asynchronous API framework.
* **Uvicorn:** Lightning-fast ASGI server.
* **WebSockets:** Bi-directional, real-time data streaming to update frontend charts without refreshing.

**AI & Machine Learning**
* **Ultralytics YOLOv8:** Custom-trained neural network for real-time marine object detection (boats, plastic bottles, etc.).
* **Google Generative AI SDK (Gemini):** Context-aware NLP Copilot that reads dynamic Python state variables.

**Web3 / Simulated Integrations**
* **Polygon / Toucan Protocol:** (Simulated) ERC-20 token minting, revenue splitting, and carbon market bridging.

---

## ⚙️ Installation / Run Instructions

### Prerequisites
* Python 3.9 or higher installed.
* A valid Google Gemini API Key.

### 1. Clone the Repository
```bash
git clone https://github.com/AdvayaBGSCET/team-byte-blazers
cd oceanix
```

### 2. Set Up Virtual Environment & Install Dependencies
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt
```
*(Note: If `requirements.txt` is missing, manually install: `fastapi uvicorn pydantic ultralytics pillow google-generativeai python-dotenv python-multipart`)*

### 3. Configure Environment Variables
Export your Gemini API key so the Copilot functions correctly.
```bash
# On Mac/Linux
export GEMINI_API_KEY="your_api_key_here"

# On Windows PowerShell
$env:GEMINI_API_KEY="your_api_key_here"
```

### 4. Run the Uvicorn Server
```bash
cd backend
uvicorn main:app --reload
```

### 5. Access the Platform
Open your browser and navigate to: `http://127.0.0.1:8000/dashboard`

---


## 📸 Screenshots & Demos

| Application Home Screen | OCEANIX Copilot |
| :---: | :---: |
| <img src="screenshots/home_screen.png" alt="Home Screen" width="100%"> | <img src="screenshots/copilot_1.png" alt="Copilot Minimized" width="48%"> <img src="screenshots/copilot_2.png" alt="Copilot Expanded" width="48%"> |

| Global Intelligence Dashboard | YOLOv8 Citizen Portal |
| :---: | :---: |
| <img src="screenshots/dashboard.png" alt="Dashboard" width="100%"> | <img src="screenshots/citizen.png" alt="Citizen Portal" width="100%"> |

| MycoNet Bioremediation Hub | Interactive Protocol Whitepaper |
| :---: | :---: |
| <img src="screenshots/myconet.png" alt="MycoNet" width="100%"> | <img src="screenshots/whitepaper.png" alt="Whitepaper" width="100%"> |

## MORE SCREENSHOTS ARE IN THE FOLDER

---

## 👨‍💻 Team Members

* **Prajval Gowda**
* **Greeshma R Gowda**
* **Sanjana B**
* **Ruthvik K**

<br>

---
<div align="center">
  <p><i>"Turn every coastal citizen into a marine sensor."</i></p>
  <p>Built for the ADVAYA 2.0 Hackathon</p>
</div>