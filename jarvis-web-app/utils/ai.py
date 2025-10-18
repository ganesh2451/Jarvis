import requests
import json

API_KEY = "your_api_key_here"  # Replace with your actual API key
API_URL = "https://openrouter.ai/api/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

def clean_response(text):
    text = text.replace('\n', ' ').replace('\r', '')
    return ' '.join(text.split())

def chat_with_deepseek(prompt):
    try:
        data = {
            "model": "deepseek/deepseek-chat",
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are Jarvis, an intelligent AI assistant. "
                        "Speak clearly and in a natural tone. Respond in the same language the user speaks. "
                        "Your response must be concise and strictly under 20 words."
                    )
                },
                {"role": "user", "content": prompt}
            ]
        }
        response = requests.post(API_URL, headers=HEADERS, data=json.dumps(data), timeout=10)
        if response.status_code == 200:
            result = response.json()
            raw_answer = result["choices"][0]["message"]["content"]
            words = clean_response(raw_answer).split()
            return ' '.join(words[:20]) if len(words) > 20 else ' '.join(words)
        else:
            return "Sorry, I couldn't get a response from the AI."
    except Exception as e:
        return "There was a problem connecting to the AI."