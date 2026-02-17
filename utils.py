import re

def extract_json(text: str) -> str:
    """
    Extracts the first JSON block from LLM output and returns as string.
    Handles extra text or code fences.
    """
    # Remove code fences if any
    text = text.replace("```json", "").replace("```", "")

    # Find the first {...} block
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        json_str = match.group(0)
        # Quick fix: quote dose if unquoted (500mg → "500mg")
        json_str = re.sub(r'"dose":\s*([0-9]+[a-zA-Z]+)', r'"dose": "\1"', json_str)
        return json_str.strip()
    else:
        print("⚠ No JSON found, returning empty JSON")
        return "{}"
