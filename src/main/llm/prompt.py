# Multi-model LLM CLI for prompting and benchmarking, supporting dynamic handler loading

import argparse
import os
import json
from typing import Optional

from main.llm.handlers import *  # brings in all get_<model>_response from handlers/__init__.py
from main.llm.handlers.registry_loader import load_model_registry, resolve_model_name
from main.llm.handlers.openai_handler import get_openai_response
from main.llm.benchmark import benchmark, benchmark_all_models



def run_prompt(
    prompt_text: Optional[str],
    model: str,
    backend: str = "gguf",
    threads: int = os.cpu_count(),
    realtime: bool = False,
    benchmark_mode: bool = False,
    export_format: Optional[str] = None
) -> str:
    """
    Programmatic entrypoint for LLM prompt execution or benchmarking.

    Args:
        prompt_text (str): Prompt to send (ignored if model="all")
        model (str): Model name or alias
        backend (str): Backend to use (gguf, transformers, huggingface)
        threads (int): CPU threads for local models
        realtime (bool): Enable real-time CPU/mem tracking
        benchmark_mode (bool): Enable performance benchmarking
        export_format (str): 'json' or 'csv'

    Returns:
        str: Result string or model response
    """
    model_registry = load_model_registry()

    if model == "all":
        dispatch = build_model_dispatch(model_registry, backend, threads)
        handle_model_all(dispatch, export_format=export_format, realtime=realtime)
        return "[INFO] Benchmark for all models complete."

    # Direct OpenAI handler
    if model.lower() == "openai":
        if benchmark_mode:
            result = benchmark(get_openai_response, prompt_text, realtime)
            return format_benchmark_result(result)
        return get_openai_response(prompt_text)

    model_name = resolve_model_name(model, model_registry)
    if model_name is None:
        raise ValueError(f"[ERROR] Unsupported model or alias: {model}")

    dispatch = build_model_dispatch(model_registry, backend, threads)
    model_fn = dispatch.get(model_name)
    if model_fn is None:
        raise RuntimeError(f"[ERROR] No handler found for {model_name}")

    if benchmark_mode:
        result = benchmark(model_fn, prompt_text, realtime=realtime)
        return format_benchmark_result(result)

    return model_fn(prompt_text)


def build_model_dispatch(model_registry: dict, backend: str, threads: int) -> dict:
    """
    Builds a dispatch dictionary mapping model names to their corresponding handler functions.

    Returns:
        dict: Model name -> handler function with backend pre-applied
    """
    dispatch = {"openai": lambda prompt: get_openai_response(prompt)}

    for model_key in model_registry:
        fn_name = f"get_{model_key.replace('-', '_')}_response"
        handler_fn = globals().get(fn_name)

        if handler_fn is None:
            print(f"[WARN] Missing handler for model: {model_key}")
            continue

        dispatch[model_key] = lambda prompt, h=handler_fn: h(
            prompt, backend=backend, threads=threads
        )

    return dispatch


def handle_model_all(dispatch, export_format=None, realtime=False):
    """
    Run benchmark for all models using a standard prompt set.

    Args:
        dispatch (dict): Model dispatch map
        export_format (str): Export format for benchmark result ('json' or 'csv')
        realtime (bool): Enable real-time resource usage tracking
    """
    prompts = [
        "Which city is the capital of Iran?",
        "Summarize the plot of 'Inception' in two sentences.",
        "Translate 'Hello, how are you?' into French."
    ]

    print(f"[INFO] Running benchmark for all models on {len(prompts)} prompts...")
    benchmark_all_models(prompts, dispatch, export_format=export_format, realtime=realtime)


def format_benchmark_result(result: dict) -> str:
    return (
        f"\nPrompt: {result['prompt']}\n"
        f"Response: {result['response']}\n\n"
        f"Time: {result['execution_time_sec']}s | "
        f"Mem: {result['memory_usage_mb']}MB | "
        f"CPU Avg: {result['cpu_percent_avg']}%\n"
    )


def print_available_models(model_registry: dict):
    """
    Display a list of supported models (remote and local) with additional info.
    Skips aliases.
    """
    print("\nAvailable models:\n")
    print("+ REMOTE:")
    print("- openai")
    print("\n+ LOCAL:")

    printed_aliases = set()
    for model_key in sorted(model_registry.keys()):

        model_info = model_registry.get(model_key, {})
        
        line = f"- {model_key}"
        details = []

        for field in ["aliases", "description", "hf_id", "quant"]:
            value = model_info.get(field)
            if value:
                details.append(f"{field}: {value}")

        if details:
            line += "  |  " + "\n  - ".join(details) + "\n"

        print(line)


def prompt():
    """
    CLI entry point for sending a prompt to a selected LLM using the desired backend.
    """
    parser = argparse.ArgumentParser(description="Multi-Model LLM Prompt Tool")
    parser.add_argument("--model", type=str, help="Model name or key")
    parser.add_argument("--prompt", type=str, help="Text prompt to send to the model (required unless --model=all)")
    parser.add_argument("--backend", type=str, default="gguf", help="Model backend: gguf | transformers | huggingface")
    parser.add_argument("--threads", type=int, default=os.cpu_count(), help="Number of CPU threads (for local models)")
    parser.add_argument("--realtime", action="store_true", help="Track CPU/memory usage in real-time")
    parser.add_argument("--benchmark", action="store_true", help="Enable performance benchmarking")
    parser.add_argument("--export", type=str, choices=["json", "csv"], help="Export benchmark results to file")
    parser.add_argument("--list-models", action="store_true", help="List all available models and exit")

    args = parser.parse_args()
    model_registry = load_model_registry()

    # Print available models if requested
    if args.list_models:
        print_available_models(model_registry)
        return

    # Validate required arguments
    if not args.model:
        parser.error("--model is required")
    if args.model != "all" and not args.prompt:
        parser.error("--prompt is required unless --model=all")

    try:
        result = run_prompt(
            prompt_text=args.prompt,
            model=args.model,
            backend=args.backend,
            threads=args.threads,
            realtime=args.realtime,
            benchmark_mode=args.benchmark,
            export_format=args.export
        )
        print(result)
    except Exception as e:
        print(f"[ERROR] {str(e)}")


# Script entry point
if __name__ == "__main__":
    prompt()