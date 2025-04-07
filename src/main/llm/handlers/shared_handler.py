import contextlib
import sys
import io
import os
import json
import urllib.request
from pathlib import Path
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

# Optional LLaMA GGUF support
try:
    from llama_cpp import Llama as LlamaCpp
    LLAMA_CPP_AVAILABLE = True
except ImportError:
    LLAMA_CPP_AVAILABLE = False


GGUF_CONFIG_FILENAME = "gguf_models.json"
DEFAULT_CONTEXT_LENGTH = 8192
DEFAULT_MAX_TOKENS = 500


def ensure_gguf_model(model_key: str) -> str:
    """
    Ensures a GGUF model is available locally. Downloads it if missing.

    Args:
        model_key (str): Key for the model in gguf_models.json.

    Returns:
        str: Absolute path to the GGUF model file.

    Raises:
        FileNotFoundError: If the config file is not found.
        ValueError: If the model_key is not present in the config.
    """
    base_dir = Path(__file__).resolve().parent.parent
    config_path = base_dir / GGUF_CONFIG_FILENAME

    if not config_path.is_file():
        raise FileNotFoundError(f"[ERROR] Config file not found: {config_path}")

    with config_path.open(encoding="utf-8") as f:
        config = json.load(f)

    if model_key not in config:
        raise ValueError(f"[ERROR] Model '{model_key}' not found in {GGUF_CONFIG_FILENAME}")

    model_info = config[model_key]
    model_path = base_dir / model_info["gguf_path"]
    download_url = model_info["download_url"]

    if not model_path.exists():
        print(f"[INFO] Downloading '{model_key}' model from {download_url}...")
        model_path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(download_url, model_path)
        print(f"[INFO] Download complete: {model_path}")

    return str(model_path)


@contextlib.contextmanager
def suppress_stdout_stderr():
    """
    A context manager to suppress C-level stdout/stderr (e.g. from llama.cpp).
    """
    with open(os.devnull, 'w') as devnull:
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = devnull
        sys.stderr = devnull
        try:
            yield
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr


def run_llama_cpp(model_path: str, prompt_text: str, threads: int = os.cpu_count()) -> str:
    """
    Runs inference using llama.cpp with a GGUF model.

    Args:
        model_path (str): Path to the GGUF model file.
        prompt_text (str): Prompt for generation.
        threads (int): Number of CPU threads to use.

    Returns:
        str: Generated text response.
    """
    if not LLAMA_CPP_AVAILABLE:
        raise RuntimeError("llama_cpp module not installed.")

    with suppress_stdout_stderr():
        llm = LlamaCpp(
            model_path=model_path,
            n_threads=threads,
            n_ctx=DEFAULT_CONTEXT_LENGTH,
            n_gpu_layers=-1,      # Set based on hardware support
            backend='metal',      # Options: 'cpu', 'cuda', 'metal'
            temperature=0.7,
            top_k=50,
            top_p=0.92,
            repeat_penalty=1.1,
            verbose=False
        )

        response = llm(prompt_text, max_tokens=DEFAULT_MAX_TOKENS)

    return response["choices"][0]["text"].strip()


def run_transformer_model(hf_model_id: str, prompt_text: str) -> str:
    """
    Runs inference using Hugging Face Transformers.

    Args:
        hf_model_id (str): Hugging Face model identifier.
        prompt_text (str): Prompt for generation.

    Returns:
        str: Generated text response.
    """
    tokenizer = AutoTokenizer.from_pretrained(hf_model_id)
    model = AutoModelForCausalLM.from_pretrained(hf_model_id, device_map="auto")
    generator = pipeline("text-generation", model=model, tokenizer=tokenizer)

    response = generator(prompt_text, max_new_tokens=DEFAULT_MAX_TOKENS, do_sample=True)
    return response[0]['generated_text'].strip()