"""Offline checks (no API key needed): python test_offline.py"""
from agent import calculate, flashcard, roll_dice
from rag_notes import build_index, search

assert calculate("7*(3+4)") == 49
assert 1 <= roll_dice(20) <= 20
assert "token" in flashcard("tokenization").lower()
chunks, df = build_index()
assert chunks, "no notes found"
hits = search("what is chunking in RAG indexing", chunks, df)
assert hits, "search returned nothing"
print("All offline checks passed. Chunks:", len(chunks))
