
# 🛡️ DarkVector Web Security Toolkit

> AI-powered web security toolkit for bug bounty hunters, penetration testers, and CTF players.
> **100% Free — No API key, No billing, Runs locally on your machine.**

![Python](https://img.shields.io/badge/Python-3.10+-green?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-green?style=flat-square&logo=fastapi)
![Ollama](https://img.shields.io/badge/AI-Ollama%20Local-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20Kali-green?style=flat-square)

---

## 🔧 Modules

| Module | Description |
|---|---|
| 🔍 **Recon Assistant** | Paste a domain → get attack surface, subdomains, endpoints, top attack vectors |
| 🔬 **Burp Request Analyzer** | Paste raw HTTP request → AI finds SQLi, IDOR, JWT, SSRF, and more |
| 📝 **Bug Report Writer** | Paste raw findings → generates clean HackerOne/Bugcrowd-ready report |
| 🚩 **CTF Web Solver** | Paste challenge description → structured hints + methodology |

---

## ⚡ Installation

### 🐧 Kali Linux / Ubuntu / Debian

```bash
# Step 1 — Install Ollama (free local AI engine)
curl -fsSL https://ollama.com/install.sh | sh

# Step 2 — Download free AI model (~4GB, one time only)
ollama pull llama3

# Step 3 — Start Ollama in background
ollama serve &

# Step 4 — Clone DarkVector
git clone https://github.com/yourusername/darkvector-toolkit.git
cd darkvector-toolkit

# Step 5 — Install Python dependencies
pip install -r requirements.txt

# Step 6 — Setup environment
cp .env.example .env

# Step 7 — Run the toolkit
python run.py
```

Open your browser at **http://localhost:8000** 🚀

---

### 🪟 Windows 10/11

```bash
# Step 1 — Download and install Ollama for Windows
# Go to: https://ollama.com/download/windows
# Run the installer

# Step 2 — Open PowerShell or CMD and download AI model
ollama pull llama3

# Step 3 — Start Ollama
ollama serve

# Step 4 — Open a NEW terminal and clone DarkVector
git clone https://github.com/mrxrobots/darkvector-toolkit.git
cd darkvector-toolkit

# Step 5 — Install Python dependencies
pip install -r requirements.txt

# Step 6 — Setup environment
copy .env.example .env

# Step 7 — Run the toolkit
python run.py
```

Open your browser at **http://localhost:8000** 🚀

---

### 🍎 macOS

```bash
# Step 1 — Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Step 2 — Download AI model
ollama pull llama3

# Step 3 — Start Ollama
ollama serve &

# Step 4 — Clone and run
git clone https://github.com/yourusername/darkvector-toolkit.git
cd darkvector-toolkit
pip install -r requirements.txt
cp .env.example .env
python run.py
```

---

## 📋 Requirements

| Requirement | Minimum |
|---|---|
| Python | 3.10+ |
| RAM | 8GB (16GB recommended) |
| Storage | 5GB free (for AI model) |
| OS | Windows 10+, Kali Linux, Ubuntu, macOS |
| Internet | Only needed to install Ollama + pull model |

---

## 🔐 Security Features

- ✅ No API key required — runs 100% locally
- ✅ No data sent to external servers — fully private
- ✅ Input sanitization — blocks XSS and injection attacks
- ✅ Rate limiting — 10 requests/minute per IP
- ✅ CORS protection — only allows configured origins
- ✅ Pydantic validation — all inputs validated before AI processing
- ✅ Perfect for bug bounty — your recon targets stay private

---

## 📁 Project Structure

```
darkvector-toolkit/
├── app/
│   ├── main.py              ← FastAPI app, CORS, rate limiting
│   ├── config.py            ← Settings loader
│   ├── routes/              ← API endpoints (recon, analyzer, reporter, ctf)
│   ├── services/
│   │   ├── ai_engine.py     ← Ollama AI integration
│   │   └── prompts.py       ← Security-focused prompt templates
│   ├── models/
│   │   └── schemas.py       ← Input validation & sanitization
│   └── static/
│       ├── css/style.css    ← Dark terminal UI
│       ├── js/app.js        ← Frontend logic
│       └── templates/       ← HTML templates
├── tests/                   ← Unit tests
├── .env.example             ← Environment template
├── requirements.txt         ← Python dependencies
└── run.py                   ← Start the app
```

---

## 🚀 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/recon | Recon & attack surface analysis |
| POST | /api/analyzer | Burp request vulnerability scanner |
| POST | /api/reporter | Bug report generator |
| POST | /api/ctf | CTF web challenge solver |
| GET | / | Main web UI |
| GET | /health | Health check |

---

## 🛠️ Troubleshooting

**Ollama not running error:**
```bash
# Start Ollama first, then run DarkVector
ollama serve &
python run.py
```

**Model not found error:**
```bash
ollama pull llama3
```

**Port already in use:**
```bash
# Kill process on port 8000
# Linux/Kali:
fuser -k 8000/tcp
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Slow response on first run:**
This is normal — Ollama loads the AI model into memory on first use. Subsequent requests are faster.

---

## ⚠️ Legal Disclaimer

This tool is intended for **authorized security testing only**.
Only use it on targets you have **explicit written permission** to test.
The developers are not responsible for any misuse of this tool.
Always follow responsible disclosure guidelines.

---

## 👥 Team

Built by the **DarkVector** team.
📺 Follow us on YouTube: **DarkVector**
⭐ Star this repo if it helped you!

---

## 📄 License

MIT License — free to use, modify, and distribute.
See [LICENSE](LICENSE) for full details.