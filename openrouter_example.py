import os
import requests
import json

# Get your API key from https://openrouter.ai/keys
# Set it as an environment variable: export OPENROUTER_API_KEY=sk-or-...
API_KEY = os.getenv("OPENROUTER_API_KEY", "<OPENROUTER_API_KEY>")

response = requests.post(
  url="https://openrouter.ai/api/v1/responses",
  headers={
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "HTTP-Referer": "<YOUR_SITE_URL>",  # Optional. Site URL for rankings on openrouter.ai.
    "X-OpenRouter-Title": "<YOUR_SITE_NAME>",  # Optional. Site title for rankings on openrouter.ai.
  },
  json={
    "model": "~openai/gpt-sol-latest",
    "input": "What is the meaning of life?"
  }
)

print(json.dumps(response.json(), indent=2))
