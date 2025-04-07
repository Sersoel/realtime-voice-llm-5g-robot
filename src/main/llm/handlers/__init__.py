from handlers.registry_loader import load_model_registry
from handlers.handler_factory import create_model_handler

model_registry = load_model_registry()

# Dynamically create handler functions for primary models, like: get_llama_response, get_phi2_response, ...
globals().update({
    f"get_{model_key.replace('-', '_')}_response": create_model_handler(
        hf_model_id=config.get("hf_id"),
        gguf_key=model_key,
        label=config.get("description", model_key)  # fallback to key if description is missing
    )
    for model_key, config in model_registry.items()
})