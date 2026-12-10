"""Activity 3 - Mini RAG over the study notes. Concepts: chunking, retrieval, grounding, citations."""
import math, re, pathlib
from collections import Counter
from openai import APIStatusError
from common import get_client, model_name

NOTES = pathlib.Path(__file__).resolve().parent.parent / "docs" / "concepts"

def chunk(text, source, size=600, overlap=100):
    """Split into overlapping passages (RAG indexing step: chunking)."""
    out, i = [], 0
    while i < len(text):
        out.append({"source": source, "text": text[i:i + size]})
        i += size - overlap
    return out

def tokens(s): return re.findall(r"[a-z0-9]+", s.lower())

def build_index():
    chunks = [c for f in sorted(NOTES.glob("*.md")) for c in chunk(f.read_text(), f.name)]
    df = Counter(t for c in chunks for t in set(tokens(c["text"])))
    return chunks, df

def search(query, chunks, df, k=3):
    """Keyword search scored with TF-IDF (Part 1 NLP concept)."""
    n, q, scored = len(chunks), tokens(query), []
    for c in chunks:
        tf = Counter(tokens(c["text"]))
        score = sum(tf[t] * math.log((n + 1) / (df[t] + 1)) for t in q if t in tf)
        scored.append((score, c))
    return [c for s, c in sorted(scored, key=lambda x: -x[0])[:k] if s > 0]

def main():
    chunks, df = build_index()
    client, model = get_client(), model_name()
    print(f"Indexed {len(chunks)} chunks. Ask about the notes (quit to exit).")
    while True:
        q = input("\nquestion> ").strip()
        if q.lower() in ("quit", "exit"): break
        hits = search(q, chunks, df)
        if not hits: print("No relevant notes found."); continue
        context = "\n\n".join(f"[{h['source']}] {h['text']}" for h in hits)
        prompt = f"Answer ONLY from the context. Cite the [file]. If the answer is missing, say so.\n\nContext:\n{context}\n\nQuestion: {q}"
        try:
            r = client.chat.completions.create(model=model, messages=[{"role": "user", "content": prompt}], temperature=0.2)
        except APIStatusError as exc:
            print(f"Chat API returned HTTP {exc.status_code}: {exc.response.text}")
            raise
        print("\nanswer>", r.choices[0].message.content)
        print("sources:", ", ".join(sorted({h['source'] for h in hits})))

if __name__ == "__main__":
    main()
