"""
Install the Google AI Python SDK

$ pip install google-generativeai

See the getting started guide for more information:
https://ai.google.dev/gemini-api/docs/get-started/python
"""

import os
from ollama_client import ollama_generate
import json


def get_quiz(course, topic, subtopic, description):
    system_prompt = (
        "You are an AI that generates quizzes.\n"
        "Output STRICT JSON only.\n"
        "Format:\n"
        "{questions:[{question, options, answerIndex, reason}]}"
    )

    user_prompt = (
        f"Course: {course}\n"
        f"Topic: {topic}\n"
        f"Subtopic: {subtopic}\n"
        f"Description: {description}\n"
        "Generate as many MCQs as needed."
    )

    response = ollama_generate(
        model="gemma3:4b",
        prompt=user_prompt,
        system_prompt=system_prompt,
        temperature=0.8
    )

    return json.loads(response)