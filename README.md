# NexusAI — Conversational AI Workspace & Chat Dashboard

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://nexusai-flask-chat-dashboard.vercel.app/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Backend-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Groq](https://img.shields.io/badge/Powered%20by-Groq%20LPU-F55036?style=for-the-badge)](https://groq.com/)
[![Pytest](https://img.shields.io/badge/Tested%20with-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://pytest.org/)

**NexusAI** is a modern, full-stack conversational AI workspace powered by **Flask** and **Groq (`openai/gpt-oss-20b`)**. Designed with a sleek developer dashboard aesthetic, it solves the common clutter of basic chatbot interfaces by providing multi-turn memory, real-time context-window telemetry, automated `pytest` validation, and zero-database browser persistence.

> **Live Deployed App:** [https://nexusai-flask-chat-dashboard.vercel.app/](https://nexusai-flask-chat-dashboard.vercel.app/)

---

## Screenshots & Verification

### 1. Live Conversational Dashboard
*Shows multi-turn chat streaming, live Context Window tracking (`4 / 20 msgs`), saved session history, and Dark/Light theme support.*

![NexusAI Dashboard Screenshot](assets/dashboard-preview.png)

### 2. Automated Pytest Suite (`4 passed in 1.29s`)
*Verifies route availability, mocked Groq API responses, and defensive payload validation without spending API credits.*

![Pytest Terminal Output](assets/pytest-results.png)

*(Note: Save your two screenshots inside an `assets/` folder in your repository as `dashboard-preview.png` and `pytest-results.png` so GitHub renders them automatically.)*

---

## Why NexusAI? (Key Advantages & Architecture Decisions)

### 1. Why a 20-Message Context Window Cap?
Every time you send a message in a multi-turn AI chat, the entire conversation history is sent back to the LLM so it remembers what you said earlier. Capping each session at **20 messages** provides four major engineering benefits:
- **Predictable Token Costs & Rate Limits:** Prevents runaway token usage when conversations grow too long, keeping requests well within Groq's free-tier TPM (Tokens Per Minute) limits.
- **Ultra-Low Latency:** Smaller payloads mean Groq's LPU inference engine responds in milliseconds rather than slowing down as history grows.
- **Higher Answer Accuracy ("Lost in the Middle" Prevention):** LLMs stay focused and follow instructions more reliably when context stays concise instead of diluted across hundreds of old turns.
- **Visual Guardrails:** The sidebar progress bar (`0 / 20 msgs`) gives users transparent feedback on session capacity and prompts a clean **New Conversation** reset before hitting API errors.

### 2. Stateless Serverless Backend + Client-Side Persistence
- **Serverless-Ready for Vercel:** `app.py` stores zero server-side state, making it 100% compatible with Vercel's stateless Python functions.
- **Private Browser Storage:** All sessions, titles, and messages are saved locally in `localStorage`, giving instant page reloads and one-click `.txt` transcript exports with zero database setup.

### 3. Production-Grade Defensive Validation & Testing
- Strict schema validation in `/chat` blocks malformed roles, empty strings, or oversized message arrays (`400 Bad Request`).
- `test_app.py` uses `pytest` and `monkeypatch` to simulate Groq responses, allowing CI/CD pipelines to verify every endpoint in ~1.3 seconds offline.

---

## Project Structure

```text
nexusai-flask-chat-dashboard/
├── app.py                  # Flask server, /chat endpoint, & Groq API client
├── test_app.py             # Pytest unit tests with monkeypatched LLM calls
├── requirements.txt        # Python dependencies (flask, groq, python-dotenv, pytest)
├── .gitignore              # Excludes .env, virtual environments, and cache files
├── assets/                 # Screenshots for README documentation
│   ├── dashboard-preview.png
│   └── pytest-results.png
├── templates/
│   └── index.html          # Workspace UI, Markdown parser, & localStorage state
└── static/
    └── style.css           # Responsive dark/light dashboard theme
```

---

## Quick Start (Local Development)

1. **Clone the repository**
   ```bash
   git clone https://github.com/palwashamushtaq123/nexusai-flask-chat-dashboard.git
   cd nexusai-flask-chat-dashboard
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=openai/gpt-oss-20b
   ```

5. **Run the server**
   ```bash
   python app.py
   ```
   Visit `http://127.0.0.1:5000` in your browser.

---

## Running Automated Tests

Execute the test suite using `pytest`:

```bash
pytest -v
```

Expected output:
- `test_app.py::test_home_page` — **PASSED**
- `test_app.py::test_chat_success` — **PASSED**
- `test_app.py::test_empty_message` — **PASSED**
- `test_app.py::test_invalid_message` — **PASSED**

---

## Deployment on Vercel

1. Push the repository to GitHub (ensure `.env` is listed in `.gitignore`).
2. Import the GitHub repository into **Vercel** (auto-detected as a **Flask** project).
3. Add `GROQ_API_KEY` and `GROQ_MODEL` (`openai/gpt-oss-20b`) under **Project Settings → Environment Variables**.
4. Deploy and access your live instance at [https://nexusai-flask-chat-dashboard.vercel.app/](https://nexusai-flask-chat-dashboard.vercel.app/).