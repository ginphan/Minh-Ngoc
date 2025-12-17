import os
import json
import google.generativeai as genai
from pathlib import Path

# Helper to find config file from anywhere in the project
def load_config():
    # Try current directory first, then parent directories
    current_path = Path(__file__).resolve().parent
    project_root = current_path.parent
    config_path = project_root / "llm_config.json"
    
    if not config_path.exists():
        # Fallback to local execution path if needed
        config_path = Path("llm_config.json")
    
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found at {config_path.absolute()}")
        
    with open(config_path, encoding="utf-8") as f:
        return json.load(f)

cfg = load_config()

api_key = os.getenv(cfg.get("api_key_env", "GOOGLE_GEMINI_API_KEY"))
if not api_key:
    # Just print a warning, don't crash immediately on import
    # This allows other modules to import this file even if key isn't set yet
    print(f"Warning: Environment variable {cfg.get('api_key_env')} is not set.")
else:
    genai.configure(api_key=api_key)

_model_instance = None

def get_model():
    global _model_instance
    if _model_instance is None:
        if not api_key:
             raise RuntimeError(f"Cannot create model: API key not set.")
             
        _model_instance = genai.GenerativeModel(
            cfg["model"],
            generation_config=genai.GenerationConfig(
                temperature=cfg.get("temperature", 0.7),
                max_output_tokens=cfg.get("max_output_tokens", 1024),
            ),
        )
    return _model_instance

def ask_llm(prompt: str) -> str:
    """Send *prompt* to Gemini and return the plain‑text response."""
    try:
        model = get_model()
        response = model.generate_content(prompt)
        # `response.text` works for the current SDK version
        try:
            return response.text
        except AttributeError:
            # Fallback for older SDK versions
            return "".join(p.text for p in response.parts if hasattr(p, "text"))
        except ValueError as e:
            # Handle blocked content or empty response
            print(f"Gemini Error: {e}")
            return "{}" # Return empty JSON-like string on failure? Or just raise
    except Exception as e:
        print(f"Error communicating with Gemini: {e}")
        return ""
