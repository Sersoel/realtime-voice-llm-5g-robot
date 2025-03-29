# src/main/llm/prompt.py

import argparse
import os

# Import model-specific response handlers
from handlers.llama_handler import get_llama_response
from handlers.mistral_handler import get_mistral_response
from handlers.openai_handler import get_openai_response


def prompt():
    """
    CLI entry point for sending a prompt to a selected LLM using the desired backend.
    """
    parser = argparse.ArgumentParser(description="Multi-Model LLM Prompt Tool")
    parser.add_argument("--model", type=str, choices=["openai", "llama", "mistral"], required=True)
    parser.add_argument("--prompt", type=str, required=True, help="Text prompt to send to the model")
    parser.add_argument("--threads", type=int, default=os.cpu_count(), help="Number of CPU threads (for local models)")
    parser.add_argument("--backend", type=str, default="gguf", help="Model backend: gguf | transformers | huggingface")

    args = parser.parse_args()

    # Model-to-handler dispatch table
    model_dispatch = {
        "openai": lambda: get_openai_response(args.prompt),
        "llama": lambda: get_llama_response(args.prompt, backend=args.backend, threads=args.threads),
        "mistral": lambda: get_mistral_response(args.prompt, backend=args.backend, threads=args.threads),
    }

    # Validate and execute selected model handler
    if args.model not in model_dispatch:
        print(f"[ERROR] Unsupported model: {args.model}")
        return

    response = model_dispatch[args.model]()
    print(response)


# Script entry point
if __name__ == "__main__":
    prompt()