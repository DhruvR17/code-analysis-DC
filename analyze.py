import google.generativeai as genai
import os
from dotenv import load_dotenv
import json
import textwrap
import time

# Load environment variables
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Please add it to .env")

genai.configure(api_key=api_key)

# Maximum chunk size in characters (adjust if needed)
MAX_CHUNK_SIZE = 4000

def chunk_code(code: str, max_size=MAX_CHUNK_SIZE):
    """Split code into chunks that fit model token limits"""
    return textwrap.wrap(code, max_size)

def build_prompt(code_chunk: str, filename: str):
    """Create prompt for Gemini; instruct to return JSON output"""
    return f"""
You are a malware code analyst.
Analyze this source code from {filename}.
Return your analysis in JSON format with keys:
"suspicious_lines", "malicious_indicators", "summary_bullets".

Code:
{code_chunk}
Ensure the output is valid JSON.
"""

def analyze_with_gemini(code: str, filename: str) -> dict:
    """Analyze code with Gemini, auto-chunking if too long, returns structured dict."""
    final_result = {
        "suspicious_lines": [],
        "malicious_indicators": [],
        "summary_bullets": []
    }

    code_chunks = chunk_code(code)
    model = genai.GenerativeModel("gemini-1.5-flash")

    for chunk in code_chunks:
        prompt = build_prompt(chunk, filename)

        # retry on error
        for attempt in range(3):
            try:
                response = model.generate_text(
                    prompt,
                    temperature=0.0,
                    max_output_tokens=1500
                )
                text_output = response.result[0].content[0].text

                # parse JSON safely
                try:
                    chunk_result = json.loads(text_output)
                except json.JSONDecodeError:
                    # fallback: wrap whole text as summary if invalid JSON
                    chunk_result = {"summary_bullets": [text_output]}

                # merge chunk results
                for key in final_result:
                    final_result[key].extend(chunk_result.get(key, []))

                break  # success, exit retry loop

            except Exception as e:
                print(f"[Gemini] Error: {e}, retry {attempt+1}/3")
                time.sleep(2)
        else:
            print(f"[Gemini] Failed to analyze chunk after 3 attempts")
            final_result["summary_bullets"].append(
                "Error: could not analyze this chunk"
            )

    return final_result
