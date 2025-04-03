# src/main/llm/prompt.py

import argparse
import os

# Import model-specific response handlers
from handlers.llama_handler import get_llama_response
from handlers.mistral_handler import get_mistral_response
from handlers.openai_handler import get_openai_response

from benchmark import benchmark, benchmark_all_models


def prompt():
    """
    CLI entry point for sending a prompt to a selected LLM using the desired backend.
    Supports benchmarking, real-time monitoring, and all-model evaluation.
    """
    parser = argparse.ArgumentParser(description="Multi-Model LLM Prompt Tool")
    parser.add_argument("--model", type=str, choices=["openai", "llama", "mistral", "all"], required=True)
    parser.add_argument("--prompt", type=str, help="Text prompt to send to the model (required unless --model=all)")
    parser.add_argument("--backend", type=str, default="gguf", help="Model backend: gguf | transformers | huggingface")
    parser.add_argument("--threads", type=int, default=os.cpu_count(), help="Number of CPU threads (for local models)")
    parser.add_argument("--realtime", action="store_true", help="Track CPU/memory usage in real-time")
    parser.add_argument("--benchmark", action="store_true", help="Enable performance benchmarking")
    parser.add_argument("--export", type=str, choices=["json", "csv"], help="Export benchmark results to file")

    args = parser.parse_args()

    # Manually enforce prompt for individual models
    if args.model != "all" and not args.prompt:
        parser.error("--prompt is required unless --model=all")

    # Dispatch table for individual models
    model_dispatch = {
        "openai": lambda prompt: get_openai_response(prompt),
        "llama": lambda prompt: get_llama_response(prompt, backend=args.backend, threads=args.threads),
        "mistral": lambda prompt: get_mistral_response(prompt, backend=args.backend, threads=args.threads),
    }

    # Handle --model all with benchmarking
    if args.model == "all" and args.benchmark:
        default_prompts = [
            "Which city is the capital of Iran?",
            "Write a Python function to calculate the Fibonacci sequence.",
            "Summarize the plot of 'Inception' in two sentences.",
            "Translate 'Hello, how are you?' into French."
        ]
        print(f"[INFO] Running benchmark for all models on {len(default_prompts)} prompts...")
        benchmark_all_models(
            prompts=default_prompts,
            model_dispatch=model_dispatch,
            realtime=args.realtime,
            export_format=args.export
        )
        return  # Avoid running anything else afterward


    # Handle single model mode (openai, llama, mistral)
    if args.model not in model_dispatch:
        print(f"[ERROR] Unsupported model: {args.model}")
        return

    model_func = model_dispatch[args.model]

    # Benchmarking single model
    if args.benchmark:
        result = benchmark(model_func, args.prompt, realtime=args.realtime)
        print(f"\nPrompt: {result['prompt']}")
        print(f"Response: {result['response']}\n")
        print(f"Time: {result['execution_time_sec']}s, Mem: {result['memory_usage_mb']}MB, CPU: {result['cpu_percent_avg']}%\n")
    
    else:
        response = model_func(args.prompt)
        print(response)


# Script entry point
if __name__ == "__main__":
    prompt()