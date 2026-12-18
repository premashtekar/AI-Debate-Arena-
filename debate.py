import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from groq import Groq

# Load environment variables from .env file
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GEMINI_API_KEY or not GROQ_API_KEY:
    raise ValueError("Missing API keys! Copy .env.example to .env and add your keys.")

gemini = genai.Client(api_key=GEMINI_API_KEY)
groq_client = Groq(api_key=GROQ_API_KEY)

GEMINI_MODEL = "gemini-3.5-flash-lite"

# Auto-pick available Groq model
available = [m.id for m in groq_client.models.list().data]
GROQ_MODEL = next(
    (m for m in ("llama-3.3-70b-versatile", "llama-3.1-8b-instant", "gemma2-9b-it") if m in available),
    available[0] if available else "llama-3.1-8b-instant",
)


def ask_gemini(prompt: str) -> str:
    response = gemini.models.generate_content(model=GEMINI_MODEL, contents=prompt)
    return response.text.strip()


def ask_groq(prompt: str) -> str:
    response = groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=350,
    )
    return response.choices[0].message.content.strip()


def run_debate(topic: str, rounds: int = 2):
    lines = []
    def log(text: str, to_file: bool = True):
        print(text)
        if to_file:
            lines.append(text)

    log("=" * 70)
    log(f"⚖️  DEBATE TOPIC: {topic}")
    log(f"🟦 Gemini ({GEMINI_MODEL}) = FOR   |   🟨 Groq ({GROQ_MODEL}) = AGAINST")
    log("=" * 70)

    # Opening Statements
    log("\n🎤 --- OPENING STATEMENTS ---")
    pro_open = ask_gemini(
        f"Formal debate: Argue IN FAVOR OF '{topic}'. Opening statement under 120 words."
    )
    log(f"\n🟦 Gemini (FOR):\n{pro_open}")

    con_open = ask_groq(
        f"Formal debate: Argue AGAINST '{topic}'. Opening statement under 120 words."
    )
    log(f"\n🟨 Groq (AGAINST):\n{con_open}")

    last_con = con_open

    # Rebuttal Rounds
    for r in range(1, rounds + 1):
        log(f"\n🔥 --- REBUTTAL ROUND {r} ---")

        pro_rebuttal = ask_gemini(
            f"You argue FOR '{topic}'. Opponent said:\n\"{last_con}\"\n"
            f"Counter directly in under 100 words."
        )
        log(f"\n🟦 Gemini (FOR):\n{pro_rebuttal}")

        con_rebuttal = ask_groq(
            f"You argue AGAINST '{topic}'. Opponent said:\n\"{pro_rebuttal}\"\n"
            f"Counter directly in under 100 words."
        )
        log(f"\n🟨 Groq (AGAINST):\n{con_rebuttal}")

        last_con = con_rebuttal

    # Closing Statements
    log("\n🎤 --- CLOSING STATEMENTS ---")
    pro_close = ask_gemini(
        f"Closing statement IN FAVOR OF '{topic}' in under 80 words."
    )
    log(f"\n🟦 Gemini (FOR Closing):\n{pro_close}")

    con_close = ask_groq(
        f"Closing statement AGAINST '{topic}' in under 80 words."
    )
    log(f"\n🟨 Groq (AGAINST Closing):\n{con_close}")

    # Judge
    log("\n⚖️ --- JUDGE'S VERDICT ---")
    verdict = ask_gemini(
        f"Impartial judge for topic '{topic}'.\n"
        f"FOR: {pro_close}\nAGAINST: {con_close}\n"
        f"Declare winner (FOR/AGAINST/DRAW) and why in under 100 words."
    )
    log(f"\n🏆 Verdict:\n{verdict}")
    log("\n" + "=" * 70)

    # Save transcript
    Path("debate_logs").mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = Path("debate_logs") / f"debate_{timestamp}.md"
    filename.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n💾 Saved transcript to: {filename}")


if __name__ == "__main__":
    topic = input("Enter a debate topic: ").strip() or "AI will create more jobs than it destroys"
    try:
        rounds = int(input("Number of rebuttal rounds (default 2): ") or "2")
    except ValueError:
        rounds = 2
    run_debate(topic, rounds)
