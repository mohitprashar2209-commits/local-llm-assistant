"""
Ollama LLM Client — Wrapper around the Ollama Python SDK.
Handles model selection, generation, and streaming with auto-start self-healing.
"""

import ollama
import time
import subprocess
import urllib.request
import os
from typing import Optional


AVAILABLE_MODELS = [
    "phi3:mini",
    "mistral:latest",
    "llama3.1:latest",
]


def is_ollama_online() -> bool:
    """Check if the local Ollama daemon is responding on port 11434."""
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=2) as resp:
            return resp.status == 200
    except Exception:
        return False


def ensure_ollama_running(timeout_seconds: int = 8) -> bool:
    """Ensure Ollama daemon is running. Auto-starts it in the background if offline."""
    if is_ollama_online():
        return True

    print("Ollama daemon is offline. Attempting auto-start in background...")
    try:
        ollama_exe = "ollama"
        local_app = os.path.expandvars(r"%LOCALAPPDATA%\Programs\Ollama\ollama.exe")
        if os.path.exists(local_app):
            ollama_exe = local_app

        creationflags = 0
        if os.name == "nt":
            creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)

        subprocess.Popen(
            [ollama_exe, "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creationflags
        )

        start = time.time()
        while time.time() - start < timeout_seconds:
            time.sleep(1)
            if is_ollama_online():
                print("Ollama daemon successfully started and ready!")
                return True
    except Exception as e:
        print(f"Warning: Could not auto-start Ollama: {e}")

    return is_ollama_online()


def list_models() -> list[str]:
    """Return list of locally available Ollama models."""
    ensure_ollama_running(timeout_seconds=4)
    try:
        models = ollama.list()
        found = [m.model for m in models.models]
        return found if found else AVAILABLE_MODELS
    except Exception as e:
        print(f"Error listing models: {e}")
        return AVAILABLE_MODELS


def generate(
    prompt: str,
    model: str = "phi3:mini",
    system_prompt: str = "",
    temperature: float = 0.7,
) -> dict:
    """
    Generate a response from the given model.
    """
    ensure_ollama_running()

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    start = time.perf_counter()
    try:
        result = ollama.chat(
            model=model,
            messages=messages,
            options={"temperature": temperature},
        )
        latency = time.perf_counter() - start

        eval_count = result.get("eval_count", 0)
        tokens_per_sec = eval_count / latency if latency > 0 else 0

        return {
            "response": result["message"]["content"],
            "model": model,
            "latency": round(latency, 3),
            "tokens_per_sec": round(tokens_per_sec, 2),
            "eval_count": eval_count,
            "success": True,
        }
    except Exception as e:
        latency = time.perf_counter() - start
        err_msg = str(e)
        if "10061" in err_msg or "Connection refused" in err_msg:
            friendly_err = "⚠️ Ollama daemon was offline. It has been auto-started in the background. Please retry your question."
        else:
            friendly_err = f"⚠️ Inference error with model {model}: {err_msg}"

        return {
            "response": friendly_err,
            "model": model,
            "latency": round(latency, 3),
            "tokens_per_sec": 0.0,
            "eval_count": 0,
            "success": False,
            "error": err_msg,
        }


def chat(
    messages: list[dict],
    model: str = "phi3:mini",
    temperature: float = 0.7,
) -> dict:
    """
    Chat with conversation history.
    """
    ensure_ollama_running()

    start = time.perf_counter()
    try:
        result = ollama.chat(
            model=model,
            messages=messages,
            options={"temperature": temperature},
        )
        latency = time.perf_counter() - start

        return {
            "response": result["message"]["content"],
            "model": model,
            "latency": round(latency, 3),
            "success": True,
        }
    except Exception as e:
        latency = time.perf_counter() - start
        return {
            "response": f"⚠️ Error communicating with model {model}: {e}",
            "model": model,
            "latency": round(latency, 3),
            "success": False,
            "error": str(e),
        }
