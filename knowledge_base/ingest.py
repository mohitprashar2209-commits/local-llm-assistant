"""
Knowledge Base — Document ingestion and ChromaDB vector store.
Chunks documents and stores embeddings for RAG retrieval.
"""

import chromadb
import os
import hashlib


# Persistent ChromaDB storage inside the local-llm-assistant project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "knowledge_base", "chroma_store")
COLLECTION_NAME = "domain_knowledge"


def get_collection() -> chromadb.Collection:
    """Get or create the ChromaDB collection."""
    client = chromadb.PersistentClient(path=DB_PATH)
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )
    return collection


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """Split text into overlapping chunks."""
    chunks = []
    # Split on paragraphs first
    paragraphs = text.split("\n\n")
    current_chunk = ""

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        if len(current_chunk) + len(para) < chunk_size:
            current_chunk += "\n\n" + para if current_chunk else para
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            # If a single paragraph is larger than chunk_size, split it
            if len(para) > chunk_size:
                words = para.split()
                current_chunk = ""
                for word in words:
                    if len(current_chunk) + len(word) + 1 < chunk_size:
                        current_chunk += " " + word if current_chunk else word
                    else:
                        chunks.append(current_chunk.strip())
                        # Keep overlap
                        overlap_words = current_chunk.split()[-overlap // 5 :]
                        current_chunk = " ".join(overlap_words) + " " + word
            else:
                current_chunk = para

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks


def ingest_text(text: str, source: str = "unknown") -> int:
    """Ingest a text document into the knowledge base. Returns number of chunks added."""
    collection = get_collection()
    chunks = chunk_text(text)

    ids = []
    documents = []
    metadatas = []

    for i, chunk in enumerate(chunks):
        chunk_id = hashlib.sha256(f"{source}:{i}:{chunk[:50]}".encode()).hexdigest()[:16]
        ids.append(chunk_id)
        documents.append(chunk)
        metadatas.append({"source": source, "chunk_index": i})

    if documents:
        collection.add(ids=ids, documents=documents, metadatas=metadatas)

    return len(documents)


def ingest_file(filepath: str) -> int:
    """Ingest a text/markdown file into the knowledge base."""
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    return ingest_text(text, source=os.path.basename(filepath))


def ingest_directory(dirpath: str) -> int:
    """Ingest all .txt and .md files from a directory."""
    total = 0
    for filename in os.listdir(dirpath):
        if filename.endswith((".txt", ".md")):
            filepath = os.path.join(dirpath, filename)
            count = ingest_file(filepath)
            print(f"  Ingested {filename}: {count} chunks")
            total += count
    return total


def query(question: str, n_results: int = 3) -> list[dict]:
    """Query the knowledge base and return relevant chunks."""
    collection = get_collection()

    if collection.count() == 0:
        return []

    results = collection.query(query_texts=[question], n_results=n_results)

    output = []
    for i in range(len(results["documents"][0])):
        output.append({
            "text": results["documents"][0][i],
            "source": results["metadatas"][0][i].get("source", "unknown"),
            "distance": results["distances"][0][i] if results.get("distances") else None,
        })
    return output


def get_stats() -> dict:
    """Return knowledge base statistics."""
    collection = get_collection()
    return {
        "total_chunks": collection.count(),
        "collection_name": COLLECTION_NAME,
    }


if __name__ == "__main__":
    import sys

    data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data")
    if os.path.exists(data_dir):
        print(f"Ingesting documents from {data_dir}...")
        total = ingest_directory(data_dir)
        print(f"Done! Ingested {total} chunks total.")
    else:
        print(f"No data directory found at {data_dir}. Please add .txt or .md files there.")
