"""
RAG Chain — Retrieves context from knowledge base and generates answer using LLM.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from app.llm.ollama_client import generate
from app.prompts.persona import get_system_prompt, format_rag_prompt
from knowledge_base.ingest import query as kb_query


def rag_generate(
    question: str,
    model: str = "phi3:mini",
    n_context_chunks: int = 3,
    temperature: float = 0.7,
) -> dict:
    """
    Full RAG pipeline:
    1. Retrieve relevant chunks from knowledge base
    2. Format prompt with context
    3. Generate answer via LLM
    
    Returns dict with response, sources, latency, and model info.
    """
    # Step 1: Retrieve context
    retrieved = kb_query(question, n_results=n_context_chunks)

    if retrieved:
        context = "\n\n---\n\n".join([chunk["text"] for chunk in retrieved])
        prompt = format_rag_prompt(question, context)
    else:
        # No knowledge base or empty — just use the question directly
        prompt = question

    # Step 2: Generate with LLM
    result = generate(
        prompt=prompt,
        model=model,
        system_prompt=get_system_prompt(),
        temperature=temperature,
    )

    # Step 3: Attach source info
    result["sources"] = [
        {"source": chunk["source"], "distance": chunk.get("distance")}
        for chunk in retrieved
    ]
    result["context_used"] = bool(retrieved)

    return result
