"""
Generate benchmark visualization charts.
Run after run_benchmark.py: python benchmarks/plot_results.py
"""

import json
import os
import sys

import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend

RESULTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results")
RESULTS_FILE = os.path.join(RESULTS_DIR, "benchmark_results.json")


def load_results():
    with open(RESULTS_FILE, "r") as f:
        return json.load(f)


def plot_latency(results, models):
    """Bar chart of average latency per model."""
    avg_latencies = []
    for model in models:
        model_results = [r for r in results if r["model"] == model and r["success"]]
        avg = sum(r["latency"] for r in model_results) / len(model_results) if model_results else 0
        avg_latencies.append(avg)

    plt.figure(figsize=(8, 5))
    bars = plt.bar(models, avg_latencies, color=["#4CAF50", "#2196F3", "#FF9800"])
    plt.ylabel("Average Latency (seconds)")
    plt.title("Model Comparison: Response Latency")
    plt.xticks(rotation=15)
    for bar, val in zip(bars, avg_latencies):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                 f"{val:.2f}s", ha="center", fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(RESULTS_DIR, "latency_comparison.png"), dpi=150)
    plt.close()
    print("Saved latency_comparison.png")


def plot_rouge(results, models):
    """Grouped bar chart of ROUGE scores."""
    import numpy as np

    metrics = ["rouge1", "rouge2", "rougeL"]
    x = np.arange(len(models))
    width = 0.25

    fig, ax = plt.subplots(figsize=(10, 5))

    for i, metric in enumerate(metrics):
        values = []
        for model in models:
            model_results = [r for r in results if r["model"] == model and r["success"]]
            avg = sum(r.get(metric, 0) for r in model_results) / len(model_results) if model_results else 0
            values.append(avg)
        ax.bar(x + i * width, values, width, label=metric.upper())

    ax.set_ylabel("Score")
    ax.set_title("Model Comparison: Response Quality (ROUGE)")
    ax.set_xticks(x + width)
    ax.set_xticklabels(models, rotation=15)
    ax.legend()
    ax.set_ylim(0, 1)
    plt.tight_layout()
    plt.savefig(os.path.join(RESULTS_DIR, "quality_comparison.png"), dpi=150)
    plt.close()
    print("Saved quality_comparison.png")


def plot_memory(results, models):
    """Bar chart of average memory usage per model."""
    avg_mem = []
    for model in models:
        model_results = [r for r in results if r["model"] == model and r["success"]]
        avg = sum(r["memory_mb"] for r in model_results) / len(model_results) if model_results else 0
        avg_mem.append(avg)

    plt.figure(figsize=(8, 5))
    bars = plt.bar(models, avg_mem, color=["#4CAF50", "#2196F3", "#FF9800"])
    plt.ylabel("Average Memory Usage (MB)")
    plt.title("Model Comparison: Memory Usage")
    plt.xticks(rotation=15)
    for bar, val in zip(bars, avg_mem):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                 f"{val:.0f}MB", ha="center", fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(RESULTS_DIR, "memory_comparison.png"), dpi=150)
    plt.close()
    print("Saved memory_comparison.png")


def plot_tokens_per_sec(results, models):
    """Bar chart of tokens per second."""
    avg_tps = []
    for model in models:
        model_results = [r for r in results if r["model"] == model and r["success"]]
        avg = sum(r["tokens_per_sec"] for r in model_results) / len(model_results) if model_results else 0
        avg_tps.append(avg)

    plt.figure(figsize=(8, 5))
    bars = plt.bar(models, avg_tps, color=["#4CAF50", "#2196F3", "#FF9800"])
    plt.ylabel("Tokens per Second")
    plt.title("Model Comparison: Generation Speed")
    plt.xticks(rotation=15)
    for bar, val in zip(bars, avg_tps):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 f"{val:.1f}", ha="center", fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(RESULTS_DIR, "speed_comparison.png"), dpi=150)
    plt.close()
    print("Saved speed_comparison.png")


if __name__ == "__main__":
    if not os.path.exists(RESULTS_FILE):
        print(f"No results found at {RESULTS_FILE}")
        print("Run benchmarks first: python benchmarks/run_benchmark.py")
        sys.exit(1)

    results = load_results()
    models = list(dict.fromkeys(r["model"] for r in results))  # preserve order, deduplicate

    os.makedirs(RESULTS_DIR, exist_ok=True)

    plot_latency(results, models)
    plot_rouge(results, models)
    plot_memory(results, models)
    plot_tokens_per_sec(results, models)

    print(f"\nAll charts saved to {RESULTS_DIR}/")
