import requests

from backend.app.config import OLLAMA_MODEL
from backend.app.config import OLLAMA_URL



def generate_roadmap(missing_skills):

    prompt = f"""
    You are an AI career mentor.

    Missing skills:
    {missing_skills}

    Generate:

    1. A detailed week-wise roadmap
    2. Beginner friendly projects
    3. Learning recommendations
    4. Practice strategy

    Format properly week by week.
    """

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json=payload
    )

    result = response.json()

    return result.get("response", "No roadmap generated")