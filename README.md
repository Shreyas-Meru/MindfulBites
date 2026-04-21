# MindfulBites: Context-Aware Smart Food Assistant

**Submission for AMD Slingshot - Campus Days**

MindfulBites is a **behavioral intelligence system** designed to help users make healthier food choices by analyzing *context* (time, mood, cravings, available time) and applying a **rule-based Decision Engine** before generating personalized, AI-powered food suggestions using the Google Gemini API.

Unlike traditional calorie trackers, MindfulBites focuses on **why cravings happen** and **how to intervene in real-time** with realistic, fast, and healthy alternatives.

## 🚀 Architecture & Tech Stack

This project is built using a modern full-stack architecture, ensuring high performance, clean separation of concerns, and an incredibly lightweight repository footprint (< 1MB).

- **Frontend:** React + Vite (Vanilla CSS for "Liquid Smooth" Glassmorphism UI)
- **Backend:** Python + FastAPI (High performance, async operations)
- **AI Integration:** Google Gemini API (Strict structured JSON generation)
- **Decision Engine:** Custom Rule-Based Intelligence Layer written in Python.

## 🧠 Core Features & Innovation

1. **Decision Engine (Rule-Based Intelligence Layer)**
   - Before hitting the AI, our Decision Engine determines the best *strategy* based on the user's context. 
   - E.g., Limited time (< 20 mins) -> `quick_healthy` strategy.
   - E.g., Stressed mood -> `comfort_healthy` strategy.
   - This ensures **logical reasoning** and **non-random, safe AI usage**.

2. **Google Gemini Integration**
   - We utilize Gemini via structured prompts to act as a behavioral assistant. 
   - It outputs strict JSON containing a healthy alternative (`meal_name`), `estimated_prep_time`, `health_score`, and the `reasoning` behind the choice.

3. **Fallback Logic & Reliability**
   - If the AI fails or the API key is missing, the backend gracefully falls back to predefined, offline-ready suggestions based on the user's input category (e.g., sweet vs. salty).

4. **Insight Engine**
   - The backend tracks contextual patterns (e.g., late-night sweet cravings) and provides immediate behavioral insights to the user on the frontend.

5. **Simulated Context Builder**
   - We simulate Google Calendar API latency to calculate "available time" which factors directly into the AI's meal recommendations.

## ⚙️ How to Run Locally

### Prerequisites
- Node.js (v18+)
- Python (v3.9+)
- Google Gemini API Key

### Backend Setup
1. Open a terminal and navigate to the `backend` folder.
2. Create a virtual environment: `python -m venv .venv`
3. Activate the environment:
   - Windows: `.\.venv\Scripts\activate`
   - Mac/Linux: `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Open the `.env` file in the `backend` directory and add your key: `GEMINI_API_KEY=your_key_here`
6. Run the server: `uvicorn main:app --reload`
   - The backend will start on `http://localhost:8000`

### Frontend Setup
1. Open a new terminal and navigate to the `frontend` folder.
2. Install dependencies: `npm install`
3. Start the Vite dev server: `npm run dev`
   - The UI will be available at `http://localhost:5173`

## ♿ Accessibility & Design

The frontend is designed with a "Liquid Smooth" glassmorphic aesthetic using pure Vanilla CSS. We prioritized:
- **Keyboard Navigation:** All inputs and buttons are accessible via `Tab`.
- **Contrast:** High contrast text on dark mode backgrounds.
- **Micro-interactions:** Smooth hover states and cubic-bezier transitions for a premium feel.

## 📌 Assumptions Made
- Users provide their mood and current cravings manually.
- The "Available Time" metric is simulated for this prototype (would connect to Google Calendar via `google-api-python-client` in production).
- Food suggestions provided by the AI are generalized recommendations and do not constitute professional medical advice.

