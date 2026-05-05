# 🚨 PulseGrid AI - Emergency Response Orchestration System

![PulseGrid AI Banner](banner.png)

## 🌐 Overview
**PulseGrid AI** is a state-of-the-art emergency orchestration system designed to optimize medical response times using AI-driven intelligence. It provides real-time GPS tracking, multi-agent reasoning for ambulance/hospital selection, and immediate first-aid instructions for responders.

Built with **Streamlit**, **Groq AI (Llama 3.3)**, and **Folium**, PulseGrid AI transforms raw emergency data into actionable mission plans.

---

## ✨ Key Features
- **🧠 Unified AI Brain:** Powered by Groq Llama 3.3 for high-speed, intelligent decision-making.
- **🛰️ Live GPS Tracking:** Dynamic map interface showing ambulance movement, patient location, and hospital routes.
- **📊 Advanced Telemetry:** Real-time calculation of survival uplift, response times, and multi-agent risk analysis.
- **🩸 Immediate First Aid:** AI-generated, high-detail medical instructions tailored to the specific injury.
- **🛣️ Traffic-Aware Routing:** Simulated traffic data integration for optimized pathfinding.
- **🌍 Public Tunneling:** Integrated ngrok support to share the dashboard globally.

---

## 🛠️ Tech Stack
- **Frontend/App Framework:** Streamlit
- **Mapping:** Folium & Streamlit-Folium
- **AI Engine:** Groq API (Llama 3.3 70B)
- **Environment:** Python 3.8+
- **Tunneling:** Pyngrok / Cloudflare

---

## 🚀 Getting Started

### 1. Prerequisites
- Python installed on your system.
- A **Groq API Key** (Get it at [console.groq.com](https://console.groq.com/)).

### 2. Installation
Clone the repository and install the dependencies:
```bash
# Clone the repo
git clone https://github.com/your-username/PulseGrid-AI.git
cd PulseGrid-AI

# Install requirements
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory (or rename `.env.example`) and add your API key:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Running the App
Start the Streamlit server:
```bash
streamlit run app.py
```

### 5. (Optional) Public Access
To share your local app with the world, run the tunnel script in a separate terminal:
```bash
python tunnel.py
```

---

## 📂 Project Structure
```text
PulseGrid-AI/
├── app.py              # Main Streamlit application logic
├── tunnel.py           # Ngrok tunnel setup for public access
├── banner.png          # Project banner image
├── requirements.txt    # Python dependencies
├── .env.example        # Template for environment variables
└── .gitignore          # Files to exclude from Git
```

---

## ⚠️ Disclaimer
This application is a **simulation** intended for demonstration and prototyping. It should not be used as a primary emergency dispatch system. Unauthorized use for malicious purposes is strictly prohibited.

---

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License
This project is licensed under the MIT License.
