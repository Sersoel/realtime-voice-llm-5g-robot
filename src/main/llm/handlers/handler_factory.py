from handlers.shared_handler import (
    ensure_gguf_model,
    run_llama_cpp,
    run_transformer_model,
    LLAMA_CPP_AVAILABLE,
)

VALID_HF_BACKENDS = {"transformers", "huggingface"}

def format_error(model: str, error: Exception) -> str:
    return f"[EXCEPTION] {model}: {str(error)}"

def create_model_handler(hf_model_id: str, gguf_key: str, label: str):
    def handler(prompt_text: str, backend: str = "gguf", threads: int = 4) -> str:
        try:
            if backend == "gguf":
                if not LLAMA_CPP_AVAILABLE:
                    return "[ERROR] GGUF backend unavailable. Install 'llama-cpp-python'."
                model_path = ensure_gguf_model(gguf_key)
                return run_llama_cpp(model_path, prompt_text, threads)
            elif backend in VALID_HF_BACKENDS:
                return run_transformer_model(hf_model_id, prompt_text)
            return f"[ERROR] Unsupported backend '{backend}'."
        except Exception as e:
            return format_error(label, e)
    return handler