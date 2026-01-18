import json
from openai import OpenAI
from .prompts import MODERATION_PROMPT
from .schemas import ModerationResult
from .config import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def classify_text(text):
    prompt = MODERATION_PROMPT.format(text=text)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    content = response.choices[0].message.content

    try:
        result = json.loads(content)
        return ModerationResult(**result)
    except Exception as e:
        return ModerationResult(
            label="NEEDS_REVIEW",
            confidence=0.0,
            explanation=f"Parsing error: {str(e)}"
        )
