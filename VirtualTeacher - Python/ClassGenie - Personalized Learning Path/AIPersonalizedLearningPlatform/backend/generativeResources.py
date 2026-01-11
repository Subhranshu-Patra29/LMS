"""
Install the Google AI Python SDK

$ pip install google-generativeai

See the getting started guide for more information:
https://ai.google.dev/gemini-api/docs/get-started/python
"""

from ollama_client import ollama_generate


def generate_resources(course, knowledge_level, description, time):
    system_prompt = (
        "You are an AI tutor. Maintain a modest, calm teaching tone. "
        "Explain concepts clearly with examples. Adapt depth to the learner."
    )

    user_prompt = (
        f"I am learning {course}. "
        f"My knowledge level is {knowledge_level}. "
        f"I want to {description}. "
        f"I want to learn it in {time}."
    )

    return ollama_generate(
        model="gemma3:4b",
        prompt=user_prompt,
        system_prompt=system_prompt,
        temperature=0.7
    )
