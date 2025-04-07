import json
from pathlib import Path

GGUF_CONFIG_FILENAME = "gguf_models.json"

def load_model_registry() -> dict:
    """
    Loads the GGUF config and generates a model registry for dynamic handler creation.
    Returns:
        dict: Primary model name -> metadata (hf_id, gguf_path, quant, etc.)
    """
    base_dir = Path(__file__).resolve().parent.parent
    config_path = base_dir / GGUF_CONFIG_FILENAME

    if not config_path.is_file():
        raise FileNotFoundError(f"[ERROR] GGUF config file not found: {config_path}")

    with config_path.open(encoding="utf-8") as f:
        raw_config = json.load(f)

    registry = {}
    for key, meta in raw_config.items():
        registry[key] = meta

    return registry

def resolve_model_name(input_name: str, registry: dict) -> str | None:
    """
    Resolve input name (can be alias) to canonical model name.
    """
    for key, meta in registry.items():
        if input_name == key or input_name in meta.get("aliases", []):
            return key
    return None