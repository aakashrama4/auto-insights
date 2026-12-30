import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def clean_llm_output(content):
    content = content.strip()

    # Remove markdown formatting
    if content.startswith("```"):
        content = content.split("```")[1]
        if content.startswith("json"):
            content = content.replace("json", "", 1).strip()

    return content


def generate_insights(news_data):

    prompt = f"""
You are an automotive industry analyst.

Return ONLY valid JSON. No explanation. No markdown.

Format:
{{
    "projects": [],
    "supply_chain": [],
    "launches": [],
    "strategy": [],
    "risks": [],
    "actions": []
}}

NEWS:
{json.dumps(news_data[:10])}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You only output valid JSON."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    cleaned = clean_llm_output(content)

    # ✅ SAVE OUTPUT
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    OUTPUT_DIR = os.path.join(BASE_DIR, "output")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    file_path = os.path.join(OUTPUT_DIR, "insights.json")

    with open(file_path, "w") as f:
        f.write(cleaned)

    return cleaned