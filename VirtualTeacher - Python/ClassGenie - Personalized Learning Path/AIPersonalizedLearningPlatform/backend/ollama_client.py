import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def ollama_generate(
    model,
    prompt,
    system_prompt=None,
    temperature=0.7,
    max_tokens=4096
):
    full_prompt = prompt
    if system_prompt:
        full_prompt = f"{system_prompt}\n\n{prompt}"

    r = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": full_prompt,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            },
            "stream": False
        },
        timeout=120
    )

    r.raise_for_status()
    data = r.json()
    print("OLLAMA RAW JSON:", data)

    response = data.get("response", "")
    return response.strip()

