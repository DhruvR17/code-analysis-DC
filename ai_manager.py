#Manages and alternates model
import json, os

STATE_FILE = ".model_state.json"

def _load_state():
    if os.path.exists(STATE_FILE):
        try:
            return json.load(open(STATE_FILE))
        except:
            pass
    return {"last_index": -1}

def _save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def _next_model():
    models = ["gemini", "deepseek"]
    state = _load_state()
    idx = (state["last_index"] + 1) % len(models)
    state["last_index"] = idx
    _save_state(state)
    return models[idx]

def analyze_with_next_model(code: str) -> dict:
    """Rotate models and return mock analysis"""
    model = _next_model()
    # --- Stub outputs (replace later with real API calls) ---
    return {
        "model": model,
        "suspicious_lines": [{"line": 1, "reason": f"Demo suspicious line ({model})"}],
        "malicious_indicators": [f"Demo malicious indicator ({model})"],
        "summary_bullets": [
            f"Demo bullet 1 from {model}",
            f"Demo bullet 2 from {model}"
        ]
    }
