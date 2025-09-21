# main.py
import json
from deepanalyze import analyze_folder

if __name__ == "__main__":
    result = analyze_folder("source_codes")
    try:
        with open("analysis_report.json", "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
        print("Done -> analysis_report.json")
    except Exception as e:
        print(f"[Error] Could not write analysis_report.json: {e}")
