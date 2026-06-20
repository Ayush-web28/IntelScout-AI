# IntelScout AI 🔍
### Autonomous Competitor Intelligence Fleet

> **Kaggle 5-Day AI Agents Capstone Project** | Track: *Agents for Business*

IntelScout AI is an autonomous multi-agent system that monitors, scrapes, analyzes, and audits competitor updates — then compiles client-ready executive intelligence reports on demand.

---

## 🧠 How It Works

Four specialized AI agents operate as a pipeline:

```
User Input → Orchestrator → Research → Analysis → Critic → Reporter → Dashboard
```

| Agent | Role |
|-------|------|
| **Research Agent** | Queries DuckDuckGo, scrapes page content with BeautifulSoup |
| **Analysis Agent** | Categorizes updates & scores impact via Gemini API |
| **Critic Agent** | Checks for hallucinations, PII leaks, and prompt injections |
| **Reporter Agent** | Compiles executive Markdown intelligence reports |

---

## ⚡ Features

- 🤖 **4-agent autonomous pipeline** — Research → Analyze → Validate → Report
- 🛡️ **Built-in security guardrails** — PII detection, injection filtering, hallucination checks
- 🔌 **Gemini API + rule-based fallback** — works with or without an API key
- 📊 **Live dashboard** — real-time agent status tracker, metrics widgets
- 📁 **Report history** — browse, view, and download all historical runs as Markdown
- 🎨 **Premium glassmorphic UI** — dark mode, micro-animations, gradient design

---

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/YOUR_USERNAME/intelscout-ai.git
cd intelscout-ai
pip install -r requirements.txt
```

### 2. Configure (Optional — enables Gemini AI analysis)

```bash
# Create .env file
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

> Without an API key, the app uses a built-in rule-based NLP analyzer as a fallback.

### 3. Run

```bash
python app.py
```

Open → **http://127.0.0.1:5000**

---

## 🏗️ Project Structure

```
intelscout-ai/
├── app.py                   ← Flask web server & API routes
├── agents/
│   ├── orchestrator.py      ← Coordinates the full pipeline
│   ├── researcher.py        ← Search + web scraper agent
│   ├── analyst.py           ← Gemini AI / NLP analysis agent
│   ├── critic.py            ← Security & quality guardrail agent
│   └── reporter.py          ← Markdown report generator agent
├── tools/
│   └── search_tool.py       ← DuckDuckGo search tool + BeautifulSoup scraper
├── templates/index.html     ← Dashboard UI
├── static/
│   ├── css/style.css        ← Glassmorphic dark-mode styling
│   └── js/main.js           ← Async pipeline triggers + live animations
├── reports/                 ← Auto-generated intelligence reports
├── test_agents.py           ← Standalone pipeline test
├── requirements.txt
├── Procfile                 ← Railway/Heroku deployment
├── render.yaml              ← Render.com deployment
└── writeup.md               ← Kaggle capstone writeup
```

---

## ☁️ Deploy to Render (Free)

1. Fork this repo on GitHub
2. Go to [render.com](https://render.com) → **New → Web Service**
3. Connect your GitHub repo
4. Set environment variable: `GEMINI_API_KEY = your_key`
5. Click **Deploy** — it uses `render.yaml` automatically

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask, BeautifulSoup, DuckDuckGo Search
- **AI**: Google Gemini API (`google-genai`), fallback rule-based NLP
- **Frontend**: Vanilla HTML5, Vanilla CSS3 (glassmorphism), Vanilla JS (ES6+)
- **Fonts & Icons**: Plus Jakarta Sans, Space Grotesk (Google Fonts), FontAwesome

---

## 🎯 Kaggle Course Concepts Demonstrated

1. **Multi-Agent Orchestration** — 4 cooperative specialized agents
2. **Tool Calling** — DuckDuckGo Search + HTTP scraper as agent tools
3. **Agent Ops & Guardrails** — Critic Agent with PII/injection/hallucination checks

---

## 📄 License

MIT License — free to use and modify.
