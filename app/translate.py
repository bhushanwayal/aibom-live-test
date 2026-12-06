"""Sample only: translation with a retired model."""
from openai import OpenAI

client = OpenAI()


def translate(text: str, language: str) -> str:
    reply = client.chat.completions.create(
        model="gpt-4-32k",
        messages=[{"role": "user", "content": f"Translate into {language}: {text}"}],
    )
    return reply.choices[0].message.content
