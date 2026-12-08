# NexusAI — Conversational Workspace & Chat Dashboard

A clean, dashboard-style AI chat web application built with **Flask**, **Groq**, and a responsive HTML/CSS/JavaScript workspace. It supports multi-turn conversations, session history in `localStorage`, context window tracking, Markdown rendering, transcript export, and automated unit tests with `pytest`.

## Features

- **Dashboard Chat Workspace**: Collapsible sidebar, live context window meter (`0 / 20` messages), response latency indicator, and dark/light theme toggle.
- **Multi-Turn Conversation Memory**: Sends conversation history to the `/chat` endpoint with server-side validation.
- **Session Management**: Create, switch, delete, and export chat transcripts as `.txt` files.
- **Markdown & Code Support**: Renders formatted replies and code blocks cleanly using `marked.js`.
- **Unit Testing Ready**: Includes `test_app.py` powered by `pytest` with mocked Groq calls so tests run fast without spending API credits.

## Project Structure

```text
nexus-ai-chatboard/
├── app.py              # Flask routes (/, /chat) and Groq API integration
├── test_app.py         # Pytest unit tests for routes, validation, and mocking
├── requirements.txt    # Python dependencies
├── .env.example        # Sample environment variable configuration
├── .gitignore          # Ignored files and folders for Git
├── templates/
│   └── index.html      # Chat workspace UI and client-side session logic
└── static/
    └── style.css       # Dashboard styles, themes, and responsive layout
```

## Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/nexusai-flask-chat-dashboard.git
   cd nexusai-flask-chat-dashboard
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=openai/gpt-oss-20b
   ```

5. **Run the application**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

## Running Tests

Run `pytest` from the project root:

```bash
pytest
```

## Deploying to Vercel

To deploy this Flask app on **Vercel**:

1. **Push your code to GitHub** (make sure `.env` is ignored and never committed).
2. **Import the repository on Vercel**:
   - Go to your Vercel Dashboard and click **Add New -> Project**.
   - Select your GitHub repository.
3. **Add Environment Variables in Vercel**:
   - Under **Environment Variables**, add:
     - `GROQ_API_KEY` = your Groq API key
     - `GROQ_MODEL` = `openai/gpt-oss-20b`
4. **Deploy**:
   - Click **Deploy**. If Vercel asks for a Python entry point or serverless configuration, ensure `app` is exposed in `app.py` (or add a `vercel.json` routing requests to `app.py`).
5. **Post-Deploy Check**:
   - Open your live Vercel URL, send a test message, and verify `/chat` returns responses cleanly.

## Notes on Serverless Deployment

- Client-side chat sessions use browser `localStorage`, so history stays per user browser.
- Keep `debug=False` in production deployments.