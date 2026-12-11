"""
Streamlit Chat UI — Main interface for the Local LLM Assistant.
Run with: streamlit run ui/app.py
"""

import streamlit as st
import sys
import os
import time

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.llm.ollama_client import list_models, generate, is_ollama_online
from app.rag.chain import rag_generate
from app.guardrails.input_guard import validate_input
from app.guardrails.output_guard import validate_output
from app.guardrails.pii_filter import redact_pii, PRESIDIO_AVAILABLE
from app.cache.response_cache import get_cached_response, cache_response, get_cache_stats
from app.prompts.persona import DOMAIN, get_system_prompt
from knowledge_base.ingest import get_stats as kb_stats


# ============================================================
# Page Config
# ============================================================
st.set_page_config(
    page_title=f"🤖 {DOMAIN} Assistant",
    page_icon="🤖",
    layout="wide",
)

st.title(f"🤖 {DOMAIN} Assistant")
st.caption("Fully local AI assistant — no external APIs, no data leaves your machine.")


# ============================================================
# Sidebar — Settings & Stats
# ============================================================
with st.sidebar:
    st.header("⚙️ Settings")

    if is_ollama_online():
        st.success("🟢 Ollama Engine: Online")
    else:
        st.warning("🟡 Starting Ollama Engine...")

    available_models = list_models()
    selected_model = st.selectbox(
        "Select Model",
        available_models,
        index=0,
    )

    use_rag = st.checkbox("📚 Use Knowledge Base (RAG)", value=True)
    use_cache = st.checkbox("⚡ Enable Response Caching", value=True)
    use_pii_filter = st.checkbox("🔒 PII Filtering", value=True)
    use_input_guard = st.checkbox("🛡️ Input Guardrails", value=True)
    use_output_guard = st.checkbox("🛡️ Output Guardrails", value=True)

    temperature = st.slider("Temperature", 0.0, 1.5, 0.7, 0.1)

    st.divider()
    st.header("📊 Stats")

    # Knowledge base stats
    try:
        kb = kb_stats()
        st.metric("Knowledge Base Chunks", kb["total_chunks"])
    except Exception:
        st.metric("Knowledge Base Chunks", "N/A")

    # Cache stats
    try:
        cs = get_cache_stats()
        col1, col2 = st.columns(2)
        col1.metric("Cache Entries", cs["total_entries"])
        col2.metric("Cache Hits", cs["total_hits"])
    except Exception:
        pass

    st.divider()
    st.caption(f"Model: {selected_model}")
    st.caption(f"PII Engine: {'Presidio' if PRESIDIO_AVAILABLE else 'Regex Fallback'}")


# ============================================================
# Chat History
# ============================================================
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("badges"):
            cols = st.columns(len(msg["badges"]))
            for i, badge in enumerate(msg["badges"]):
                cols[i].caption(badge)


# ============================================================
# Chat Input
# ============================================================
if prompt := st.chat_input("Ask a question..."):
    # Display user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    badges = []

    # --- INPUT GUARDRAILS ---
    if use_input_guard:
        input_check = validate_input(prompt)
        if not input_check["is_safe"]:
            response_text = f"⚠️ {input_check['reason']}"
            badges.append("🛡️ Blocked by input guard")
            with st.chat_message("assistant"):
                st.warning(response_text)
                st.caption("🛡️ Blocked by input guardrails")
            st.session_state.messages.append({
                "role": "assistant",
                "content": response_text,
                "badges": badges,
            })
            st.stop()

    # --- PII FILTERING ---
    filtered_prompt = prompt
    if use_pii_filter:
        pii_result = redact_pii(prompt)
        if pii_result["has_pii"]:
            filtered_prompt = pii_result["redacted_text"]
            pii_types = [p["type"] for p in pii_result["pii_found"]]
            badges.append(f"🔒 PII redacted: {', '.join(pii_types)}")

    # --- CACHE CHECK ---
    if use_cache:
        cached = get_cached_response(filtered_prompt, selected_model)
        if cached:
            badges.append(f"⚡ Cache hit (#{cached['hit_count']})")
            with st.chat_message("assistant"):
                st.markdown(cached["response"])
                badge_cols = st.columns(len(badges))
                for i, badge in enumerate(badges):
                    badge_cols[i].caption(badge)
            st.session_state.messages.append({
                "role": "assistant",
                "content": cached["response"],
                "badges": badges,
            })
            st.stop()

    # --- GENERATE RESPONSE ---
    with st.chat_message("assistant"):
        with st.spinner(f"Thinking with {selected_model}..."):
            start_time = time.perf_counter()

            try:
                if use_rag:
                    result = rag_generate(
                        question=filtered_prompt,
                        model=selected_model,
                        temperature=temperature,
                    )
                else:
                    result = generate(
                        prompt=filtered_prompt,
                        model=selected_model,
                        system_prompt=get_system_prompt(),
                        temperature=temperature,
                    )
            except Exception as e:
                result = {
                    "response": f"⚠️ An error occurred during generation: {e}",
                    "latency": time.perf_counter() - start_time,
                    "success": False,
                    "context_used": False,
                    "sources": []
                }

            response_text = result["response"]

            # --- OUTPUT GUARDRAILS ---
            if use_output_guard:
                output_check = validate_output(response_text)
                if output_check["blocked"]:
                    response_text = output_check["text"]
                    badges.append("🛡️ Output filtered")
                if output_check["warnings"]:
                    for w in output_check["warnings"]:
                        badges.append(f"⚠️ {w}")
                response_text = output_check["text"]

            # --- CACHE STORE ---
            if use_cache:
                cache_response(filtered_prompt, selected_model, response_text)

            # --- DISPLAY ---
            st.markdown(response_text)

            # Show metadata
            latency = result.get("latency", time.perf_counter() - start_time)
            badges.append(f"⏱️ {latency:.2f}s")
            badges.append(f"🤖 {selected_model}")

            if result.get("context_used"):
                badges.append("📚 RAG")

            badge_cols = st.columns(min(len(badges), 5))
            for i, badge in enumerate(badges[:5]):
                badge_cols[i].caption(badge)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response_text,
        "badges": badges,
    })
