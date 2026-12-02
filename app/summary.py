"""Sample only: summaries with a retired completion model."""
from openai import OpenAI

client = OpenAI()


def summarise(text: str) -> str:
    reply = client.completions.create(model="text-davinci-003", prompt="Summarise:\n" + text, max_tokens=200)
    return reply.choices[0].text
