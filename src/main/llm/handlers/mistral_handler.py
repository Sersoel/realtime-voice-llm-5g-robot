# src/main/llm/handlers/mistral_handler.py

from handlers.shared_handler import (
    ensure_gguf_model,
    run_llama_cpp,
    run_transformer_model,
    LLAMA_CPP_AVAILABLE,
)

# Default Hugging Face model ID for Mistral
DEFAULT_MISTRAL_HF_MODEL = "mistralai/Mistral-7B-Instruct-v0.1"

def get_mistral_response(prompt_text: str, backend: str = "gguf", threads: int = 4) -> str:
    """
    Generates a response from the Mistral model using the specified backend.

    Args:
        prompt_text (str): Input prompt for the model.
        backend (str): Inference backend: 'gguf' (local) or 'transformers' (HF API).
        threads (int): Number of CPU threads for GGUF (ignored for Transformers).

    Returns:
        str: Generated response or descriptive error message.
    """
    try:
        if backend == "gguf":
            if not LLAMA_CPP_AVAILABLE:
                return "[ERROR] GGUF backend unavailable. Install 'llama-cpp-python' to enable it."

            # Ensure the GGUF model is available locally
            model_path = ensure_gguf_model("mistral")

            # Run local inference using llama.cpp
            return run_llama_cpp(model_path, prompt_text, threads)

        elif backend in {"transformers", "huggingface"}:
            # Run inference using Hugging Face Transformers
            return run_transformer_model(DEFAULT_MISTRAL_HF_MODEL, prompt_text)

        # Fallback for unsupported backend types
        return f"[ERROR] Unsupported backend '{backend}'. Choose 'gguf' or 'transformers'."

    except Exception as e:
        # Generic error handler for unexpected runtime issues
        return f"[EXCEPTION] Mistral error with backend '{backend}': {str(e)}"