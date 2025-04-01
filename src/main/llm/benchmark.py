# src/main/llm/benchmark.py

import os
import time
import psutil
import json
import csv
import threading
from datetime import datetime
from typing import Callable, Dict, List, Tuple, Any


def monitor_resources(interval: float = 0.1) -> Tuple[Dict[str, bool], Dict[str, List[float]], threading.Thread]:
    """
    Tracks CPU and memory usage over time in a background thread.

    Args:
        interval (float): Sampling interval in seconds (default is 0.1s).

    Returns:
        tuple: A tuple containing:
            - stop_flag (dict): A mutable stop signal to end monitoring.
            - usage (dict): Collected CPU and memory usage stats.
            - thread (Thread): The running monitoring thread.
    """
    usage = {"cpu": [], "mem": []}
    process = psutil.Process()
    stop_flag = {"stop": False}

    def collect():
        while not stop_flag["stop"]:
            usage["cpu"].append(psutil.cpu_percent(interval=None))
            usage["mem"].append(process.memory_info().rss / 1024 / 1024)  # Convert bytes to MB
            time.sleep(interval)

    thread = threading.Thread(target=collect, daemon=True)
    thread.start()
    return stop_flag, usage, thread


def benchmark(model_func: Callable[[str], str], prompt: str, realtime: bool = False) -> Dict[str, Any]:
    """
    Benchmarks a model function with the given prompt, measuring time, memory, and CPU.

    Args:
        model_func (Callable): A callable that takes a prompt string and returns a response.
        prompt_text (str): Prompt for LLM.
        realtime (bool): Whether to track resource usage in real time.

    Returns:
        dict: Dictionary with benchmarking results and the model's response.
    """
    start_time = time.time()

    if realtime:
        stop_flag, usage, thread = monitor_resources()

    response = model_func(prompt)

    if realtime:
        stop_flag["stop"] = True
        thread.join()

        cpu_avg = round(sum(usage["cpu"]) / len(usage["cpu"]), 2) if usage["cpu"] else 0.0
        mem_max = round(max(usage["mem"]), 2) if usage["mem"] else 0.0
    else:
        # On-demand snapshot for quick, non-realtime benchmark
        process = psutil.Process()
        cpu_avg = psutil.cpu_percent(interval=0.1)
        mem_max = round(process.memory_info().rss / 1024 / 1024, 2)

    return {
        "prompt": prompt,
        "response": response[:300],  # limit preview to 300 chars
        "execution_time_sec": round(time.time() - start_time, 2),
        "memory_usage_mb": mem_max,
        "cpu_percent_avg": cpu_avg
    }


def _export_results(results: List[Dict[str, Any]], export_format: str) -> None:
    """
    Handles exporting benchmark results to JSON or CSV format.

    Args:
        results (list): List of benchmark result dictionaries.
        export_format (str): 'json' or 'csv'.
    """
    if not export_format:
        return

    # Define output directory relative to this file
    output_dir = os.path.join(os.path.dirname(__file__), "benchmarks")
    os.makedirs(output_dir, exist_ok=True)  # Create if it doesn't exist

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"benchmark_results_{timestamp}.{export_format}"
    filepath = os.path.join(output_dir, filename)

    if export_format == "json":
        with open(filepath, "w") as f:
            json.dump(results, f, indent=4)
        print(f"[INFO] Benchmark results saved to {filename}")

    elif export_format == "csv":
        with open(filepath, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=[
                "model", "prompt", "response", "execution_time_sec", "memory_usage_mb", "cpu_percent_avg"
            ])
            writer.writeheader()
            writer.writerows(results)
        print(f"[INFO] Benchmark results saved to {filename}")

    else:
        print(f"[WARNING] Unknown export format: {export_format}")

def benchmark_all_models(
    prompts: List[str],
    model_dispatch: Dict[str, Callable[[str], str]],
    export_format: str = None,
    realtime: bool = False
    ) -> None:
    """
    Runs benchmarks on multiple models and optionally exports the results.

    Args:
        prompts (list): ProA list of prompts to test against each model.
        model_dispatch (dict): A mapping of model names to callable functions.
        export_format (str, optional): 'json' or 'csv' to export results to file.
        realtime (bool): If True, tracks resource usage over time.
    """
    results = []
    for model_name, model_func in model_dispatch.items():
        print(f"\n=== Benchmarking: {model_name.upper()} ===")
        for prompt in prompts:
            result = benchmark(model_func, prompt, realtime=realtime)
            result["model"] = model_name
            results.append(result)

            # Display a brief summary of the benchmark result
            print(
                f"Prompt: {prompt}\n"
                f"Response: {result['response']}\n"
                f"Time: {result['execution_time_sec']}s | "
                f"Mem: {result['memory_usage_mb']}MB | "
                f"CPU Avg: {result['cpu_percent_avg']}%\n"
                )

    _export_results(results, export_format)
