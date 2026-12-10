# Part 1 – AI concepts (study notes)

## 1. AI workloads and Responsible AI
- Workloads: generative AI and agents, text/NLP, speech, computer vision, information extraction, RAG.
- Six Responsible AI principles: fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability.

## 2. Generative AI and agents
- **LLM**: predicts the most probable next token, repeatedly. SLMs are smaller versions.
- **Token**: word, sub-word or punctuation with a unique ID. **Embedding**: vector that encodes meaning; compare with cosine similarity.
- **Transformer**: positional encoding + attention (multi-head). Encoder builds embeddings; decoder predicts the next token (masked attention in training).
- **Prompts**: system prompt sets behaviour; user prompt is the request; conversation history is re-sent each turn. Good prompts are clear, specific, give context and examples.
- **Agent** = LLM + instructions + tools. Knowledge tools give context; action tools do things. Multi-agent systems split work between specialists.

## 3. Natural language processing
- Preparing text: corpus, tokens, normalization, stop-word removal, n-grams, stemming vs lemmatization, part-of-speech tagging.
- Statistical: frequency analysis, TF-IDF, bag-of-words with Naive Bayes, TextRank summaries.
- Semantic: Word2Vec, GloVe, contextual embeddings; vector arithmetic (dog + young ~ puppy).
- Tasks: sentiment, classification, summarization, keyword extraction, named entity recognition.

## 4. AI speech
- Speech-to-text: audio capture -> pre-processing (MFCC) -> acoustic model (phonemes) -> language model -> decoding (beam search) -> post-processing.
- Text-to-speech: text normalization -> linguistic analysis (grapheme-to-phoneme) -> prosody -> waveform generation (mel-spectrogram + neural vocoder).

## 5. Computer vision
- CNN: filter kernels -> feature maps -> pooling -> flatten -> fully connected -> softmax.
- Vision transformers: split image into patches, use attention.
- Multimodal models: language + vision encoders, cross-modal attention.

## 6. Information extraction
- OCR pipeline: image acquisition -> pre-processing -> text region detection -> character recognition -> output (text, format, coordinates).
- Field extraction maps text to named fields to get structured data.

## 7. Retrieval-augmented generation (RAG)
- Grounds answers in your own data to reduce generic answers.
- Indexing: extract/clean -> metadata + access control -> chunk (slight overlap) -> embed -> index.
- Search types: keyword, vector, hybrid.
