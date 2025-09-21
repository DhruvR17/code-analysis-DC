import os, datetime
from ai_manager import analyze_with_next_model

def analyze_file(filepath: str) -> dict:
    try:
        code = open(filepath, "r", errors="ignore").read()
    except Exception as e:
        return {"file": filepath, "error": str(e)}

    result = analyze_with_next_model(code)
    return {
        "file": filepath,
        "model_used": result["model"],
        "suspicious_lines": result.get("suspicious_lines", []),
        "malicious_indicators": result.get("malicious_indicators", []),
        "summary_bullets": result.get("summary_bullets", [])
    }

def analyze_folder(folder: str) -> dict:
    allowed_ext = {".py", ".js", ".c", ".cpp", ".ps1", ".sh", ".php", ".java"}
    reports = []
    for root, _, files in os.walk(folder):
        for fn in files:
            if os.path.splitext(fn)[1].lower() in allowed_ext:
                print(f"[deepanalyze] {fn}")
                reports.append(analyze_file(os.path.join(root, fn)))
    return {"scanned_at": datetime.datetime.utcnow().isoformat()+"Z", "reports": reports}
