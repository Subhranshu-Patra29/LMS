from ollama_client import ollama_generate
import json
import re

SUBTOPICS_PATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Personalized Learning Path\\subtopics.json"

with open(SUBTOPICS_PATH, "r") as f:
    SUBTOPICS_DATA = json.load(f)

def create_roadmap(subject, topic, time, knowledge_level, completed_subtopics=None):
    available_subtopics = SUBTOPICS_DATA.get(subject, {}).get(topic)

    if available_subtopics:
        remaining = [s for s in available_subtopics if s not in (completed_subtopics or [])]
        subtopic_text = "\n".join(remaining)
    else:
        subtopic_text = "No fixed subtopics. You may decide."

    system_prompt = (
        "You generate personalized learning roadmaps.\n"
        "Return STRICT JSON.\n"
        "All keys must be lowercase."
    )

    user_prompt = f"""
    Topic: {topic}
    Time: {time}
    Level: {knowledge_level}

    Subtopics:
    {subtopic_text}

    Output format:
    {{
      "week 1": {{
        "topic": "{topic}",
        "subtopics": [
          {{"subtopic": "...", "time": "...", "description": "..."}}
        ]
      }}
    }}
    """

    response = ollama_generate(
        model="gemma3:4b",
        prompt=user_prompt,
        system_prompt=system_prompt,
        temperature=0.6
    )

    print("RAW OLLAMA RESPONSE:\n", response)

    if not response.strip():
        return {
            "error": "empty_response",
            "message": "Ollama returned no output. Check model name or prompt length."
        }

    try:
        return safe_json_parse(response)
    except Exception as e:
        return {
            "error": "Failed to parse roadmap JSON",
            "details": str(e),
            "raw_response": response
        }

def safe_json_parse(text):
    if not text:
        raise ValueError("Empty response from model")

    # Try direct parse first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Extract JSON block if wrapped in markdown
    match = re.search(r"\{[\s\S]*\}", text)
    if match:
        return json.loads(match.group())

    raise ValueError("No valid JSON found in model output")