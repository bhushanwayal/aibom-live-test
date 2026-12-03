"""Sample only: a completion with a retired model."""
from openai import OpenAI

client = OpenAI()


def complete(prompt: str) -> str:
    return client.completions.create(model="text-davinci-003", prompt=prompt, max_tokens=100).choices[0].text
