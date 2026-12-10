"""Activity 2 - Tiny agent. Concepts: agent = model + instructions + tools (tools are actions)."""
import ast, json, operator, random
from common import get_client, model_name

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg}

def calculate(expression: str):
    """Safely evaluate basic arithmetic (no eval)."""
    def ev(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.operand))
        raise ValueError("unsupported expression")
    return ev(ast.parse(expression, mode="eval").body)

def roll_dice(sides: int = 6):
    return random.randint(1, max(2, int(sides)))

FLASHCARDS = {
    "tokenization": "Splitting text into tokens, each with a unique ID.",
    "embedding": "A vector that encodes meaning; similar meaning = similar direction.",
    "rag": "Retrieval-augmented generation: ground answers in retrieved data.",
    "agent": "An LLM plus instructions plus tools.",
    "ocr": "Optical character recognition: turn text in images into text.",
}
def flashcard(topic: str):
    return FLASHCARDS.get(topic.lower(), "No card yet. Add it to FLASHCARDS in agent.py!")

REGISTRY = {"calculate": calculate, "roll_dice": roll_dice, "flashcard": flashcard}
TOOLS = [
    {"type": "function", "function": {"name": "calculate", "description": "Evaluate basic arithmetic.", "parameters": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]}}},
    {"type": "function", "function": {"name": "roll_dice", "description": "Roll a die with N sides.", "parameters": {"type": "object", "properties": {"sides": {"type": "integer"}}}}},
    {"type": "function", "function": {"name": "flashcard", "description": "Get a one-line AI-901 concept definition.", "parameters": {"type": "object", "properties": {"topic": {"type": "string"}}, "required": ["topic"]}}},
]
INSTRUCTIONS = "You are Dice & Brain, a playful study agent. Use tools whenever they help (maths, dice, flashcards). Keep answers short and fun."

def main():
    client, model = get_client(), model_name()
    messages = [{"role": "system", "content": INSTRUCTIONS}]
    print("Dice & Brain agent. Try: 'Roll a d20 and tell me what 7*(3+4) is' or 'Flashcard for RAG'. Type quit to exit.")
    while True:
        text = input("\nyou> ").strip()
        if text.lower() in ("quit", "exit"): break
        messages.append({"role": "user", "content": text})
        for _ in range(5):  # agent loop: model -> tool -> model
            try:
                r = client.chat.completions.create(model=model, messages=messages, tools=TOOLS)
            except Exception as e:
                print("API error:", e); break
            msg = r.choices[0].message
            messages.append(msg)
            if not msg.tool_calls:
                print("\nagent>", msg.content); break
            for call in msg.tool_calls:
                args = json.loads(call.function.arguments or "{}")
                try: result = REGISTRY[call.function.name](**args)
                except Exception as e: result = f"error: {e}"
                print(f"  [tool] {call.function.name}({args}) -> {result}")
                messages.append({"role": "tool", "tool_call_id": call.id, "content": str(result)})

if __name__ == "__main__":
    main()
