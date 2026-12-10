"""Activity 1 - Persona chatbot. Concepts: system prompt, user prompt, conversation history, tokens, temperature."""
from common import get_client, model_name

PERSONAS = {
    "pirate": "You are Captain Byte, a pirate tutor. Explain AI-901 concepts in short pirate-style answers (max 80 words).",
    "grandma": "You are a kind grandma who explains AI concepts with kitchen analogies. Keep answers under 80 words.",
    "quizmaster": "You are Quiz Master for the AI-901 exam. Ask ONE multiple-choice question at a time, wait for the answer, then explain briefly and ask the next.",
    "robot": "You are a very literal robot. Answer concisely and always end with 'BEEP'.",
}
HELP = "Commands: /persona NAME | /temp 0.0-1.5 | /tokens | /reset | /help | /quit\nPersonas: " + ", ".join(PERSONAS)

def main():
    client, model = get_client(), model_name()
    persona, temp, history, used = "pirate", 0.7, [], 0
    print("AI-901 Buddy\n" + HELP)
    while True:
        text = input(f"\nyou ({persona}, temp {temp})> ").strip()
        if not text:
            continue
        if text == "/quit": break
        if text == "/help": print(HELP); continue
        if text == "/reset": history = []; print("History cleared (the model remembers nothing now)."); continue
        if text == "/tokens": print(f"Tokens used this session: {used}"); continue
        if text.startswith("/persona"):
            name = text.split(maxsplit=1)[-1]
            if name in PERSONAS: persona, history = name, []; print("Persona changed; history cleared.")
            else: print("Unknown persona.")
            continue
        if text.startswith("/temp"):
            try: temp = float(text.split()[1]); print("Temperature set.")
            except (IndexError, ValueError): print("Usage: /temp 0.7")
            continue
        history.append({"role": "user", "content": text})
        messages = [{"role": "system", "content": PERSONAS[persona]}] + history
        try:
            r = client.chat.completions.create(model=model, messages=messages, temperature=temp)
        except Exception as e:
            history.pop(); print("API error:", e); continue
        reply = r.choices[0].message.content
        history.append({"role": "assistant", "content": reply})
        if r.usage: used += r.usage.total_tokens or 0
        print("\nbot>", reply)

if __name__ == "__main__":
    main()
