import os
from openai import OpenAI


def summarize_findings(findings):
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return "AI summary unavailable — set the OPENAI_API_KEY environment variable to enable this feature."

    client = OpenAI(api_key=api_key)
    prompt = f"""You are a penetration testing assistant. Summarize these reconnaissance findings
for a target web app and suggest 2-3 likely next steps for a pentester. Be concise.

Findings:
{findings}
"""
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"AI summary failed: {e}"
