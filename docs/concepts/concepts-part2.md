# Part 2 – AI apps and agents on Azure (study notes)

## 1. Microsoft Foundry platform
- Foundry brings together **models** (catalog), **agents**, **tools** (speech, vision, language, document intelligence) and **knowledge** (Foundry IQ).
- A **Foundry resource** is the Azure resource (hosting, governance, security, quotas). A **project** is the workspace for one use case (agents, files, indexes, connections).
- Portal workflow: create project -> deploy a model from the catalog -> test in the Playground -> use it in your app.
- **Client-server**: the client collects input and sends a request; the model deployment runs inference and returns output. Endpoints use REST + JSON, protected by an API key or Microsoft Entra token. SDKs build the REST calls for you.

## 2. Generative AI and agents
- Agent = model + instructions + tools. Tools are actions (Code Interpreter, functions, MCP servers); knowledge is context (RAG with citations).
- Use an agent in code through the Foundry Projects SDK and the Project API.

## 3. Text analysis
- Two approaches: general-purpose models or Azure Language. An agent can use Azure Language through MCP.

## 4. Speech
- Speech-to-text and text-to-speech APIs; Voice Live for speech-capable agents.

## 5. Computer vision
- Multimodal image analysis, image generation, video generation.

## 6. Information extraction
- Azure Content Understanding: ingestion -> analysis -> structured output for documents, audio and video, using analyzers and schemas.

## 7. Foundry IQ
- Managed knowledge layer. Knowledge bases organise sources. Agentic retrieval splits a question into subqueries, searches in parallel and returns cited, permission-aware results.

## 8. Voice agents
- Listen -> reason -> speak. Configure instructions, voice and greeting; test and tune turn detection.
