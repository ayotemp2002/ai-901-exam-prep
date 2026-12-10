# Practical project: AI-901 Buddy (free, playful)

Build and play with three small apps using a **free API key**. Each one maps to exam concepts.

| App | Run | Concepts you practise |
|---|---|---|
| Persona chatbot | `python chatbot.py` | system vs user prompt, history, tokens, temperature |
| Dice & Brain agent | `python agent.py` | agent = model + instructions + tools |
| Notes RAG | `python rag_notes.py` | chunking, TF-IDF retrieval, grounding, citations |

## Setup (10 minutes)
1. Install Python 3.10+.
2. `cd project && python -m venv .venv` then activate it (`source .venv/bin/activate` or `.venv\Scripts\activate` on Windows).
3. `pip install -r requirements.txt`
4. Get a free key: [../docs/02-api-key-setup.md](../docs/02-api-key-setup.md). Copy `.env.example` to `.env` and paste your key.
5. Check the setup without a key: `python test_offline.py`

## Challenges
1. Pirate vs grandma: ask both "What is a token?". Same question, different **system prompt**.
2. Type `/temp 0` then `/temp 1.5` and ask for a joke. What changes?
3. Type `/reset` mid-conversation and ask "what did I just say?" Why does the bot forget? (history is re-sent each turn).
4. Use the `quizmaster` persona and score yourself on 5 questions.
5. In `agent.py`, add a new tool (e.g. `coin_flip`) and watch the `[tool]` lines to see the agent decide to use it.
6. In `rag_notes.py`, ask a question the notes do not answer. A grounded bot should say so.
7. Bonus: change `chunk(size=...)` and see how answers change.

## Map to the exam
- Client -> endpoint -> deployed model: `common.py`
- Prompts and history: `chatbot.py`
- Tools and agents: `agent.py`
- Retrieval and grounding: `rag_notes.py`

## Troubleshooting
- **Missing API_KEY**: `.env` not created or key not pasted.
- **429 error**: free-tier rate limit; wait and retry.
- **Model not found**: change `MODEL` in `.env` to a current model name from your provider.
- **Tool calls fail**: pick a model that supports function calling.
