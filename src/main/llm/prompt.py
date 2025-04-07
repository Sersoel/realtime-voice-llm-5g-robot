# Multi-model LLM CLI for prompting and benchmarking, supporting dynamic handler loading

import argparse
import os
import json

from handlers import *  # brings in all get_<model>_response from handlers/__init__.py
from handlers.registry_loader import load_model_registry, resolve_model_name
from handlers.openai_handler import get_openai_response
from benchmark import benchmark, benchmark_all_models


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
        # if model_key in printed_aliases:
            # continue

        model_info = model_registry.get(model_key, {})
        # aliases = model_info.get("aliases", [])
        # printed_aliases.update(aliases)

        line = f"- {model_key}"
        details = []

        for field in ["aliases", "description", "hf_id", "quant"]:
            value = model_info.get(field)
            if value:
                details.append(f"{field}: {value}")

        if details:
            line += "  |  " + "\n  - ".join(details) + "\n"

        print(line)


def build_model_dispatch(model_registry: dict, args: argparse.Namespace) -> dict:
    """
    Builds a dispatch dictionary mapping model names to their corresponding handler functions.

    Args:
        model_registry (dict): Loaded registry of all model configurations.
        args (Namespace): Parsed CLI arguments.

    Returns:
        dict: Model name -> handler function with backend pre-applied
    """
    dispatch = {"openai": lambda prompt: get_openai_response(prompt)}

    for model_key in model_registry:
        fn_name = f"get_{model_key.replace('-', '_')}_response"
        handler_fn = globals().get(fn_name)

        if handler_fn is None:
            print(f"[WARN] Skipping missing handler for model: {model_key}")
            continue

        dispatch[model_key] = lambda prompt, h=handler_fn: h(
            prompt, backend=args.backend, threads=args.threads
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
        "Write a Python function to calculate the Fibonacci sequence.",
        "Summarize the plot of 'Inception' in two sentences.",
        "Translate 'Hello, how are you?' into French."
    ]

    print(f"[INFO] Running benchmark for all models on {len(prompts)} prompts...")
    benchmark_all_models(prompts, dispatch, export_format=export_format, realtime=realtime)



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

    # Build model dispatch map
    dispatch = build_model_dispatch(model_registry, args)

    # --model all -> run benchmark for all models
    if args.model == "all":
        handle_model_all(dispatch, export_format=args.export, realtime=args.realtime)
        return

    model_name = resolve_model_name(args.model, model_registry)
    if args.model != "all" and model_name is None:
        print(f"[ERROR] Unsupported model or alias: {args.model}")
        return

    # Get the model name
    model_fn = dispatch[model_name]

    # Handle benchmarking or direct prompt execution
    if args.benchmark:
        result = benchmark(model_fn, args.prompt, realtime=args.realtime)
        print(f"\nPrompt: {result['prompt']}")
        print(f"Response: {result['response']}\n")
        print(f"Time: {result['execution_time_sec']}s, "
              f"Mem: {result['memory_usage_mb']}MB, "
              f"CPU: {result['cpu_percent_avg']}%\n")
    
    else:
        response = model_fn(args.prompt)
        print(response)


# Script entry point
if __name__ == "__main__":
    prompt()