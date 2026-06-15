import json
import ollama


MODEL_NAME = "gemma3"


def classify_email(email):
    prompt = f"""
You are an email triage assistant.

Classify this email into exactly one category:
- Important / Action Required
- Recruiter / Job Opportunity
- Banking / Finance
- Marketing / Promotions
- Personal
- Low Priority
- Unknown

Return only valid JSON with these fields:
category, priority, confidence, reason, suggested_action

Rules:
- priority must be one of: High, Medium, Low
- confidence must be a number between 0 and 1
- reason should be short
- suggested_action should be short

Email:
From: {email["from"]}
Subject: {email["subject"]}
Snippet: {email["snippet"]}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json"
    )

    text = response["message"]["content"]

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {
            "category": "Unknown",
            "priority": "Medium",
            "confidence": 0.0,
            "reason": "Could not parse local model response.",
            "suggested_action": "Review manually."
        }
