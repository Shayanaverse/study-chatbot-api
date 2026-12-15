# Study Chatbot API

A Flask REST API that connects to the Google Gemini API to act as a simple study helper chatbot.

## How it works
POST a message to /chat and get an AI-generated explanation back in simple words.

## Tech Stack
Python, Flask, Google Gemini API

## Setup
```
py -m pip install flask google-genai
$env:GEMINI_API_KEY="your-key"
py app.py
```

## Endpoint
| Method | URL | Body | Returns |
|--------|-----|------|---------|
| POST | /chat | {"message": "Explain what an API is"} | {"reply": "..."} |

## Notes
- The API key is read from an environment variable and is never stored in the code.
- Includes input validation and error handling.