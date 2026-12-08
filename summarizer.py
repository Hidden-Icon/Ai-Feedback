import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-20b")
PROMPT = (
    "You summarize customer feedback for a business owner. "
    "Reply in exactly this format: "
    "Overall sentiment: positive, negative or mixed. "
    "Then 3 short bullet points with the main themes. "
    "Then one sentence with a suggested action."
)


def summarize(feedback: str) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": feedback},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content


def main():
    print("Paste customer feedback, then press Enter on an empty line:")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    feedback = " ".join(lines).strip()
    if not feedback:
        print("No feedback entered.")
        return

    try:
        print()
        print(summarize(feedback))
    except Exception as error:
        print("Could not reach the AI service:", error)


if __name__ == "__main__":
    main()