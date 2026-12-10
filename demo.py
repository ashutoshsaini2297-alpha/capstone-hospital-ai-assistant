"""Tiny, transparent retrieval demo for synthetic hospital admin policies.
Run: python demo.py
Not for clinical use. Uses only Python's standard library.
"""
from pathlib import Path
import re

DOCS = Path(__file__).parent / "knowledge_base"
# Restrict retrieval to the two policy documents, not design or governance notes.
STOP = {
    "what", "when", "where", "which", "are", "the", "for", "does", "can",
    "you", "tell", "me", "about", "is", "a", "an", "of", "to", "on", "in",
    "s", "hospital", "policy", "document", "documents", "please"
}

def tokens(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}

def load_documents():
    docs = []
    for path in sorted(DOCS.glob("*_policy.md")):
        text = path.read_text(encoding="utf-8")
        docs.append((path.name, text))
    return docs

def answer(question):
    q = tokens(question)
    if not q:
        return "Please ask a specific question about the approved administrative policies."
    scored = []
    for name, text in load_documents():
        body = tokens(text)
        overlap = len(q & body)
        # Require at least two meaningful matching terms to reduce generic false matches.
        if overlap >= 2:
            scored.append((overlap, name, text))
    if not scored:
        return "I cannot find sufficient support in the approved documents. Please contact the responsible hospital department."
    scored.sort(key=lambda item: item[0], reverse=True)
    if len(scored) > 1 and scored[0][0] == scored[1][0]:
        return "The available documents are ambiguous. Please contact the document owner."
    best = scored[0]
    lines = [line.strip() for line in best[2].splitlines() if line.strip() and not line.startswith("#") and not line.startswith("**")]
    evidence = " ".join(lines[:3])
    return f"{evidence}\n\nSource: {best[1]} (synthetic policy pack). Verify the current approved version with the document owner."

if __name__ == "__main__":
    print("Hospital Operations Information Assistant — synthetic demo")
    print("Ask a non-clinical policy question. Type 'exit' to quit.")
    while True:
        q = input("\nQuestion: ").strip()
        if q.lower() in {"exit", "quit"}:
            break
        print("\n" + answer(q))
