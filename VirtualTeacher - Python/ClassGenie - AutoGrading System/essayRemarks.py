import ollama

MODEL_NAME = "gemma3:4b"

# Rubric definition
true_rubrics = """
Following are the specific guidelines for the Content score:
IMPORTANT: Content - 8 points in total
- Level 1: 6-8 points:
    - Content is complete with appropriate details
    - Expression is closely related to the topic
- Level 2: 3-5 points:
    - Content is mostly complete
    - Expression is fundamentally related to the topic
- Level 3: 0-2 points:
    - Content is incomplete
    - Expression is barely related or completely unrelated to the topic

Following are the specific guidelines for the Language score:
IMPORTANT: Language - 8 points in total
- Level 1: 6-8 points:
    - Language is fluent and varied, with strong vocabulary, grammar, and sentence structures.
    - Minimal to no errors.
- Level 2: 3-5 points:
    - Language is generally correct but shows limited vocabulary or occasional grammar errors.
    - Expression is understandable but lacks richness.
- Level 3: 0-2 points:
    - Frequent grammatical mistakes, poor vocabulary, or awkward phrasing that interferes with clarity.

Following are the specific guidelines for the Structure score:
IMPORTANT: Structure 4 points in total
- Level 1: 3-4 points: 
    - Essay has a clear introduction, body, and conclusion. Logical flow of ideas with effective transitions.
- Level 2: 1-2 points:
    - Some structure present but may lack clarity or smooth transitions. Conclusion or introduction may be weak.
- Level 3: 0 points: No clear structure; ideas are scattered and disconnected.
"""

# Function to build the prompt
def build_prompt(student_prompt: str, essay: str) -> str:
    return f"""
As a virtual evaluator with expertise in English composition, your role is to critically analyze and grade student essays according to a predetermined set of rubrics. You are to act as an impartial judge and evaluate the essays based on the quality of the writing and adherence to the essay prompt.

The total score should be assigned, where higher scores represent higher quality: 
1. Content (on a scale of 0 to 8)
2. Language (on a scale of 0 to 8)
3. Structure (on a scale of 0 to 4)

Here are the specific guidelines for each score:
{true_rubrics}

Sample Essay Prompt: 
{student_prompt}

Student's Essay to Evaluate:
{essay}

Your output must include two parts:

1. Scores in the exact list format:
[Content Score, Language Score, Structure Score]

2. Feedback in this format:
- Good Points: (list key strengths of the essay)
- Weak Points: (list issues or weaknesses)
- Suggestions for Improvement: (list practical improvements, including points the student missed that are relevant to the topic, how to improve the quality of writing etc.)

IMPORTANT: 
    - Do not mix the scores and feedback. Always start with the score list on the first line, then provide feedback.
    - Do not add polite closing remarks such as "let me know if you’d like me to elaborate". Your output must only include the scores and feedback, nothing else.
"""

# Function to call Gemma via Ollama
def essay_remarks(student_prompt: str, essay: str):
    prompt = build_prompt(student_prompt, essay)
    
    result = ollama.generate(model=MODEL_NAME, prompt=prompt)
    response_text = result['response']
    response_text = "Grading Format - [Content Score(X/8), Language Score(X/8), Structure Score(X/4)]\nTotal marks may vary and is not a sum of above scores.\n\n" + response_text

    return response_text

