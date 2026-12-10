# Get a free API key (no Azure needed)

The project uses the **OpenAI-compatible chat API pattern**, so it works with several providers. You only change three values in `.env`: `API_KEY`, `BASE_URL`, `MODEL`.

## Option A – Google Gemini (Google AI Studio)
1. Sign in at https://aistudio.google.com with a Google account.
2. Create an API key.
3. In `.env` set:
   - `BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/`
   - `MODEL=gemini-flash-latest`  (if you get a "model not found" error, copy a current Flash model name from AI Studio)

## Option B – any other OpenAI-compatible provider
Use the provider's docs to find its base URL, an API key and a model name that supports chat (and tool calling for `agent.py`).

> **Free tiers change often.** Limits, models and eligibility are set by the provider and can change at any time; check the provider's current page. If you see HTTP 429 errors, wait a minute (rate limit) and try again.

## Safety rules
- Never commit your key. `.env` is already in `.gitignore`.
- Do not paste personal or private data into prompts.
- If a key leaks, delete it in the provider dashboard and create a new one.

## Later: Microsoft Foundry
The same code pattern (client -> endpoint -> deployed model) is what Foundry uses. When you have Azure access, you can point `BASE_URL`, `API_KEY` and `MODEL` at a Foundry deployment (follow the Foundry endpoint unit in Module 2.1).
