"""
Benchmark Harness — Compare models on quality, latency, and memory usage.
Run with: python benchmarks/run_benchmark.py
"""

import sys
import os
import json
import time
import psutil
import csv

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.llm.ollama_client import generate
from app.prompts.persona import get_system_prompt

try:
    from rouge_score import rouge_scorer
    ROUGE_AVAILABLE = True
except ImportError:
    ROUGE_AVAILABLE = False


# ============================================================
# Benchmark Dataset
# ============================================================
BENCHMARK_FILE = os.path.join(os.path.dirname(__file__), "dataset.json")
RESULTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "results")

MODELS = [
    "phi3:mini",
    "mistral:latest",
    "llama3.1:latest",
]


def load_dataset() -> list[dict]:
    """Load benchmark Q&A dataset."""
    if not os.path.exists(BENCHMARK_FILE):
        print(f"Warning: No dataset found at {BENCHMARK_FILE}")
        print("Creating sample dataset...")
        create_sample_dataset()

    with open(BENCHMARK_FILE, "r") as f:
        return json.load(f)


def create_sample_dataset():
    """Create a sample benchmark dataset. REPLACE with your domain questions!"""
    dataset = [
        {
            "question": "What are the prerequisites for the Computer Science major?",
            "gold_answer": "The prerequisites for the Computer Science major typically include Mathematics (Calculus I & II, Linear Algebra, Discrete Mathematics), introductory programming courses, and basic data structures and algorithms."
        },
        {
            "question": "How do I apply for a semester leave of absence?",
            "gold_answer": "To apply for a leave of absence, you need to submit a formal application to the Dean's office, get approval from your academic advisor, and complete the leave of absence form before the deadline, usually 2 weeks before the semester starts."
        },
        {
            "question": "What is the minimum GPA required to graduate?",
            "gold_answer": "The minimum GPA required to graduate is typically 2.0 (C average) for undergraduate programs and 3.0 (B average) for graduate programs."
        },
        {
            "question": "Can I change my major after the second year?",
            "gold_answer": "Yes, you can change your major after the second year, but you may need to complete additional prerequisite courses and it might extend your graduation timeline. You should consult with your academic advisor to plan the transition."
        },
        {
            "question": "What are the library operating hours during exams?",
            "gold_answer": "During exam periods, the library typically extends its hours to 24/7 operation, starting one week before final exams and continuing through the exam period."
        },
    ]

    os.makedirs(os.path.dirname(BENCHMARK_FILE), exist_ok=True)
    with open(BENCHMARK_FILE, "w") as f:
        json.dump(dataset, f, indent=2)
    print(f"Sample dataset created at {BENCHMARK_FILE}")
    print("⚠️  Please add more domain-specific questions for better benchmarks!")


def compute_rouge(prediction: str, reference: str) -> dict:
    """Compute ROUGE scores."""
    if not ROUGE_AVAILABLE:
        return {"rouge1": 0.0, "rouge2": 0.0, "rougeL": 0.0}

    scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)
    scores = scorer.score(reference, prediction)
    return {
        "rouge1": round(scores["rouge1"].fmeasure, 4),
        "rouge2": round(scores["rouge2"].fmeasure, 4),
        "rougeL": round(scores["rougeL"].fmeasure, 4),
    }


def benchmark_model(model: str, dataset: list[dict]) -> list[dict]:
    """Run benchmark on a single model."""
    results = []
    process = psutil.Process()

    print(f"\n{'='*60}")
    print(f"Benchmarking: {model}")
    print(f"{'='*60}")

    for i, item in enumerate(dataset):
        question = item["question"]
        gold_answer = item.get("gold_answer", "")

        print(f"  [{i+1}/{len(dataset)}] {question[:60]}...", end=" ", flush=True)

        # Measure memory before
        mem_before = process.memory_info().rss / 1024**2  # MB

        # Generate response
        start = time.perf_counter()
        try:
            result = generate(
                prompt=question,
                model=model,
                system_prompt=get_system_prompt(),
                temperature=0.3,  # Lower for consistent benchmarks
            )
            response = result["response"]
            latency = time.perf_counter() - start
            tokens_per_sec = result.get("tokens_per_sec", 0)
            success = True
        except Exception as e:
            response = f"ERROR: {e}"
            latency = time.perf_counter() - start
            tokens_per_sec = 0
            success = False

        # Measure memory after
        mem_after = process.memory_info().rss / 1024**2

        # Compute quality scores
        rouge = compute_rouge(response, gold_answer) if gold_answer and success else {}

        result_entry = {
            "model": model,
            "question": question,
            "gold_answer": gold_answer,
            "response": response,
            "latency": round(latency, 3),
            "tokens_per_sec": tokens_per_sec,
            "memory_mb": round(mem_after, 1),
            "memory_delta_mb": round(mem_after - mem_before, 1),
            "success": success,
            **rouge,
        }
        results.append(result_entry)

        status = f"{'✓' if success else '✗'} {latency:.1f}s"
        if rouge:
            status += f" | ROUGE-L: {rouge.get('rougeL', 0):.3f}"
        print(status)

    return results


def run_all_benchmarks():
    """Run benchmarks on all models and save results."""
    dataset = load_dataset()
    print(f"\nLoaded {len(dataset)} benchmark questions")
    print(f"Models to benchmark: {', '.join(MODELS)}")

    all_results = []

    for model in MODELS:
        results = benchmark_model(model, dataset)
        all_results.extend(results)

    # Save results
    os.makedirs(RESULTS_DIR, exist_ok=True)

    # Save as JSON
    json_path = os.path.join(RESULTS_DIR, "benchmark_results.json")
    with open(json_path, "w") as f:
        json.dump(all_results, f, indent=2)
    print(f"\nResults saved to {json_path}")

    # Save summary as CSV
    csv_path = os.path.join(RESULTS_DIR, "benchmark_summary.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Model", "Avg Latency (s)", "Avg Tokens/s",
            "Avg ROUGE-1", "Avg ROUGE-2", "Avg ROUGE-L",
            "Avg Memory (MB)", "Success Rate"
        ])

        for model in MODELS:
            model_results = [r for r in all_results if r["model"] == model]
            successful = [r for r in model_results if r["success"]]

            if successful:
                avg_latency = sum(r["latency"] for r in successful) / len(successful)
                avg_tps = sum(r["tokens_per_sec"] for r in successful) / len(successful)
                avg_r1 = sum(r.get("rouge1", 0) for r in successful) / len(successful)
                avg_r2 = sum(r.get("rouge2", 0) for r in successful) / len(successful)
                avg_rl = sum(r.get("rougeL", 0) for r in successful) / len(successful)
                avg_mem = sum(r["memory_mb"] for r in successful) / len(successful)
                success_rate = len(successful) / len(model_results)

                writer.writerow([
                    model,
                    f"{avg_latency:.2f}",
                    f"{avg_tps:.1f}",
                    f"{avg_r1:.4f}",
                    f"{avg_r2:.4f}",
                    f"{avg_rl:.4f}",
                    f"{avg_mem:.0f}",
                    f"{success_rate:.0%}",
                ])

    print(f"Summary saved to {csv_path}")

    # Print summary table
    print(f"\n{'='*80}")
    print("BENCHMARK SUMMARY")
    print(f"{'='*80}")
    print(f"{'Model':<25} {'Latency':>10} {'Tok/s':>8} {'ROUGE-L':>10} {'Memory':>10}")
    print(f"{'-'*25} {'-'*10} {'-'*8} {'-'*10} {'-'*10}")

    for model in MODELS:
        model_results = [r for r in all_results if r["model"] == model and r["success"]]
        if model_results:
            avg_lat = sum(r["latency"] for r in model_results) / len(model_results)
            avg_tps = sum(r["tokens_per_sec"] for r in model_results) / len(model_results)
            avg_rl = sum(r.get("rougeL", 0) for r in model_results) / len(model_results)
            avg_mem = sum(r["memory_mb"] for r in model_results) / len(model_results)
            print(f"{model:<25} {avg_lat:>8.2f}s {avg_tps:>7.1f} {avg_rl:>9.4f} {avg_mem:>8.0f}MB")

    return all_results


if __name__ == "__main__":
    run_all_benchmarks()
