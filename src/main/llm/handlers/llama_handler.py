# src/main/llm/handlers/llama_handler.py

from handlers.shared_handler import (
    ensure_gguf_model,
    run_llama_cpp,
    run_transformer_model,
    LLAMA_CPP_AVAILABLE,
)

# Default Hugging Face model ID for LLaMA
DEFAULT_LLAMA_HF_MODEL = "meta-llama/Llama-2-7b-chat-hf"

def get_llama_response(prompt_text: str, backend: str = "gguf", threads: int = 4) -> str:
    """
    Generates a response from the LLaMA model using the specified backend.

    Args:
        prompt_text (str): Prompt to feed the model.
        backend (str): Inference backend: 'gguf' (local) or 'transformers' (HF API).
        threads (int): Number of threads (applicable to GGUF backend only).

    Returns:
        str: Generated response or descriptive error.
    """
    try:
        if backend == "gguf":
            if not LLAMA_CPP_AVAILABLE:
                return "[ERROR] GGUF backend unavailable. Please install 'llama-cpp-python'."

            # Ensure local GGUF model is available
            model_path = ensure_gguf_model("llama")

            # Run inference using llama.cpp with specified thread count
            return run_llama_cpp(model_path, prompt_text, threads)

        elif backend in {"transformers", "huggingface"}:
            # Run inference using Hugging Face Transformers pipeline
            return run_transformer_model(DEFAULT_LLAMA_HF_MODEL, prompt_text)

        # Unsupported backend specified
        return f"[ERROR] Unsupported backend '{backend}'. Choose 'gguf' or 'transformers'."

    except Exception as e:
        # Handle and return unexpected runtime errors
        return f"[EXCEPTION] LLaMA error with backend '{backend}': {str(e)}"