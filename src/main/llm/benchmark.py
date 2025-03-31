# src/main/llm/benchmark.py

import time
import psutil
import json
import csv
import threading
from datetime import datetime


def monitor_resources(interval=0.1):
    """
    Tracks CPU and memory usage over time in a background thread.

    Args:
        interval (float): Sampling interval in seconds.

    Returns:
        tuple: (stop_flag, usage_dict, thread)
    """
    usage = {"cpu": [], "mem": []}
    process = psutil.Process()
    stop_flag = {"stop": False}

    def collect():
        while not stop_flag["stop"]:
            usage["cpu"].append(psutil.cpu_percent(interval=None))
            usage["mem"].append(process.memory_info().rss / 1024 / 1024)  # MB
            time.sleep(interval)

    thread = threading.Thread(target=collect)
    thread.start()
    return stop_flag, usage, thread


def benchmark(model_func, prompt_text, realtime=False):
    """
    Runs model inference with optional performance tracking.

    Args:
        model_func (function): Callable to generate response.
        prompt_text (str): Prompt for LLM.
        realtime (bool): Enable continuous tracking if True.

    Returns:
        dict: Benchmark metrics and generated output.
    """
    start_time = time.time()

    if realtime:
        stop_flag, usage, thread = monitor_resources()

    response = model_func(prompt_text)

    if realtime:
        stop_flag["stop"] = True
        thread.join()
        cpu_avg = round(sum(usage["cpu"]) / len(usage["cpu"]), 2) if usage["cpu"] else 0.0
        mem_max = round(max(usage["mem"]), 2) if usage["mem"] else 0.0
    else:
        process = psutil.Process()
        cpu_avg = psutil.cpu_percent(interval=0.1)
        mem_max = round(process.memory_info().rss / 1024 / 1024, 2)

    return {
        "prompt": prompt_text,
        "response": response[:300],  # limit preview to 300 chars
        "execution_time_sec": round(time.time() - start_time, 2),
        "memory_usage_mb": mem_max,
        "cpu_percent_avg": cpu_avg
    }


def benchmark_all_models(prompts, model_dispatch, export_format=None, realtime=False):
    """
    Runs benchmarks on all models with given prompts.

    Args:
        prompts (list): Prompts to evaluate.
        model_dispatch (dict): Model name → callable mapping.
        realtime (bool): Track system usage over time.

    Side Effects:
        Prints and optionally writes results to disk.
    """
    results = []
    for model_name, model_func in model_dispatch.items():
        print(f"\n=== Benchmarking: {model_name.upper()} ===")
        for prompt in prompts:
            result = benchmark(model_func, prompt, realtime=realtime)
            result["model"] = model_name
            results.append(result)
            print(f"Prompt: {prompt}\nResponse: {result['response']}...\nTime: {result['execution_time_sec']}s, Mem: {result['memory_usage_mb']}MB, CPU: {result['cpu_percent_avg']}%\n")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
