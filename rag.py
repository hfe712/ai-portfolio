"""A small RAG (retrieval-augmented generation) pipeline, built from scratch.
 
1. Load:     read every .md / .txt file in the knowledge/ folder
2. Chunk:    split each file into small, focused pieces
3. Embed:    turn each piece into a vector (a list of numbers capturing its meaning)
4. Retrieve: embed the question and find the pieces whose vectors are most similar
 
The page then sends only those pieces to the model, so its answer is grounded in them.
"""
 
import hashlib
from pathlib import Path
 
import numpy as np
 
KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"
EMBED_MODEL = "text-embedding-3-small"
MAX_CHUNK_CHARS = 1200  # keeps each chunk focused on one topic
 
 
def knowledge_files():
    """All documents to index. Files starting with "_" are drafts and are skipped."""
    files = sorted(KNOWLEDGE_DIR.glob("*.md")) + sorted(KNOWLEDGE_DIR.glob("*.txt"))
    return [f for f in files if not f.name.startswith("_")]
 
 
def knowledge_fingerprint():
    """A short ID that changes whenever any document changes, so the index rebuilds."""
    digest = hashlib.sha256()
    for path in knowledge_files():
        digest.update(path.name.encode())
        digest.update(path.read_bytes())
    return digest.hexdigest()[:16]
 
 
def chunk_document(source, text):
    """Split a document at its headings, then by paragraph if a section is too long."""
    sections, heading, lines = [], "", []
    for line in text.splitlines():
        if line.startswith("#"):
            sections.append((heading, "\n".join(lines).strip()))
            heading, lines = line.lstrip("#").strip(), []
        else:
            lines.append(line)
    sections.append((heading, "\n".join(lines).strip()))
 
    chunks = []
    for heading, body in sections:
        paragraphs = [p.strip() for p in body.split("\n\n") if p.strip()]
        piece = ""
        for paragraph in paragraphs:
            if piece and len(piece) + len(paragraph) > MAX_CHUNK_CHARS:
                chunks.append(_make_chunk(source, heading, piece))
                piece = ""
            piece = f"{piece}\n\n{paragraph}" if piece else paragraph
        if piece:
            chunks.append(_make_chunk(source, heading, piece))
    return chunks
 
 
def _make_chunk(source, heading, text):
    # Keep the heading inside the chunk text so its embedding knows the context
    full_text = f"{heading}\n{text}" if heading else text
    return {"source": source, "heading": heading or "(intro)", "text": full_text}
 
 
def embed_texts(client, texts):
    """Turn a list of texts into unit-length vectors using OpenAI's embedding model."""
    response = client.embeddings.create(model=EMBED_MODEL, input=texts)
    vectors = np.array([item.embedding for item in response.data], dtype=np.float32)
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
 
 
def build_index(client):
    """Load, chunk and embed every document. Returns (chunks, vectors)."""
    chunks = []
    for path in knowledge_files():
        chunks.extend(chunk_document(path.name, path.read_text(encoding="utf-8")))
    if not chunks:
        raise ValueError("No documents found in the knowledge/ folder.")
    vectors = embed_texts(client, [c["text"] for c in chunks])
    return chunks, vectors
 
 
def retrieve(client, question, chunks, vectors, top_k=4, min_score=0.2):
    """Find the chunks most similar in meaning to the question.
 
    Because every vector has length 1, a dot product gives the cosine similarity:
    about 1.0 means "same meaning", near 0 means "unrelated".
    """
    question_vector = embed_texts(client, [question])[0]
    scores = vectors @ question_vector
    best = np.argsort(scores)[::-1][:top_k]
    return [{**chunks[i], "score": float(scores[i])} for i in best if scores[i] >= min_score]