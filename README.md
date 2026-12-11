# 🤖 Domain-Specific Local LLM Assistant

> Fully local AI assistant with guardrails, RAG, and multi-model benchmarking.
> **No external APIs. No data leaves your machine.**

## Team
- Mohit Prashar
- Hasil  
- Tamire Lokesh Datta

## Features
- 🧠 **RAG Pipeline** — ChromaDB-powered knowledge base for domain-specific answers
- 🛡️ **Input Guardrails** — Blocks prompt injection, unsafe topics, and out-of-scope queries
- 🛡️ **Output Guardrails** — Filters toxic, harmful, or leaked system prompt content
- 🔒 **PII Filtering** — Presidio-powered detection and redaction of personal information
- ⚡ **Response Caching** — SQLite cache to avoid redundant LLM calls
- 📊 **Multi-Model Benchmarking** — Compare Phi-3, Mistral, and Llama 3.1

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_lg
```

### 2. Ensure Ollama is Running
```bash
ollama list   # should show phi3:mini, mistral, llama3.1
```

### 3. Add Domain Documents
Place `.txt` or `.md` files in the `data/` folder, then ingest:
```bash
python knowledge_base/ingest.py
```

### 4. Launch the Chat UI
```bash
streamlit run ui/app.py
```

### 5. Run Benchmarks
```bash
python benchmarks/run_benchmark.py
python benchmarks/plot_results.py
```

## Project Structure
```
local-llm-assistant/
├── app/
│   ├── llm/ollama_client.py       # Ollama API wrapper
│   ├── rag/chain.py               # RAG pipeline
│   ├── guardrails/
│   │   ├── input_guard.py         # Input safety checks
│   │   ├── output_guard.py        # Output safety checks
│   │   └── pii_filter.py          # PII detection & redaction
│   ├── cache/response_cache.py    # SQLite response cache
│   └── prompts/persona.py         # Domain persona & prompts
├── knowledge_base/
│   └── ingest.py                  # Document chunking & embedding
├── benchmarks/
│   ├── dataset.json               # Benchmark Q&A pairs
│   ├── run_benchmark.py           # Benchmarking harness
│   └── plot_results.py            # Generate comparison charts
├── data/                          # Domain documents (add your .txt/.md files here)
├── results/                       # Benchmark outputs & charts
├── ui/app.py                      # Streamlit chat interface
└── requirements.txt
```

## Architecture
```
User Input → Input Guardrails → PII Filter → Cache Check
    ↓ (cache miss)
Prompt Engine (Persona + RAG Context) → Ollama (Local LLM) → Output Guardrails → Response
```

## Models Benchmarked
| Model | Parameters | Quantization |
|-------|-----------|-------------|
| Phi-3 Mini | 3.8B | Q4_K_M |
| Mistral 7B | 7B | Q4_K_M |
| Llama 3.1 8B | 8B | Q4_K_M |
