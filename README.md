# ⚖️ AI Debate Arena 🥊

Watch **Google Gemini** and **Groq (Llama)** go head-to-head in a structured, multi-round debate on any topic you choose!

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Gemini](https://img.shields.io/badge/AI-Google%20Gemini-orange)
![Groq](https://img.shields.io/badge/AI-Groq-red)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🚀 Features
- 🎤 **Opening Statements** — Both AIs state their stance.
- 🔥 **Rebuttal Rounds** — They directly read and attack each other's previous points.
- 📜 **Closing Statements** — Final summary from both sides.
- 🏆 **Impartial Judge** — Gemini switches hats to crown a winner (FOR / AGAINST / DRAW).
- 💾 **Auto-Save Transcripts** — Saves every debate as a `.md` file in `debate_logs/`.
- 🆓 **100% Free Tier** — Uses Google Gemini & Groq free APIs.

---

## 📦 Setup

### 1. Clone the repo
bash
git clone https://github.com/YOUR_USERNAME/ai-debate-arena.git
cd ai-debate-arena

### 2. Create virtual environment & install dependencies
bash
python -m venv env
# Windows:
.\env\Scripts\activate
# Mac/Linux:
source env/bin/activate

pip install -r requirements.txt
3. Add your API keys
Copy .env.example to .env and fill in your keys:

env
GEMINI_API_KEY=your_gemini_key
GROQ_API_KEY=your_groq_key
🔑 Gemini Key: aistudio.google.com/apikey

🔑 Groq Key: console.groq.com/keys

4. Run the debate
bash
python debate.py
🖥️ Example Output
text
Enter a debate topic: Artificial Intelligence is a threat to creativity
Number of rebuttal rounds (default 2): 2

⚖️ DEBATE TOPIC: Artificial Intelligence is a threat to creativity
🟦 Gemini = FOR | 🟨 Groq = AGAINST

🎤 --- OPENING STATEMENTS ---
🟦 Gemini (FOR): AI models remix and homogenize human expression...
🟨 Groq (AGAINST): AI is merely a new brush for artists, not a replacement...
...
🏆 Verdict: AGAINST wins on grounds of historical precedent...
💾 Saved transcript to: debate_logs/debate_20261218_143000.md
🛠️ Built With
Google GenAI SDK
Groq SDK
python-dotenv for key management

📝 License
MIT
---

### 🚀 How to push this to GitHub
Open PowerShell in your project folder (`C:\Users\DELL\OneDrive\Documents\GENAI SERIES YT`) and run:

```powershell
git init
git add .
git commit -m "Initial commit: AI Debate Arena"
# Create a new repo on github.com, then copy the URL it gives you:
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-debate-arena.git
git push -u origin main
(Make sure your .env file is in .gitignore — it is in the code above — so your API keys aren't uploaded!)
