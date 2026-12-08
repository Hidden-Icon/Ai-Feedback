# AI Feedback Summarizer

A small Python tool that turns raw customer feedback into a short summary: overall sentiment, three main themes, and a suggested action. It sends the text to an LLM (Large Language Model) through Groq's free API.

## Run
1. python -m venv venv
2. venv\Scripts\Activate.ps1
3. python -m pip install -r requirements.txt
4. Create a .env file with: GROQ_API_KEY=your-key and LLM_MODEL=openai/gpt-oss-20b
5. python summarizer.py

## Example input
The delivery was late and the rider was rude, but the food was great. Support never replied to my email.

## Limitations
- One request per run, no history
- Output is plain text and is not checked for format
- Reviews are sent to a third-party API, so no private customer data should be used