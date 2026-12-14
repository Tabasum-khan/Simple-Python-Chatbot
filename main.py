import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)

api_key = os.getenv("GROQ_API_KEY")

print("API key loaded:", bool(api_key))
print("API key starts with gsk:", api_key.startswith("gsk_") if api_key else False)

client = Groq(api_key=api_key)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")

client = Groq(api_key=api_key)


def chatbot_response(message):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful and friendly AI chatbot."
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {e}"


def start_chatbot():
    print("Welcome to AI Chatbot!")

    name = input("Enter your name: ").strip()

    if not name:
        name = "User"

    print(f"Chatbot: Hello {name}! How can I help you?")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        if not user_input:
            print("Chatbot: Please enter something.")
            continue

        response = chatbot_response(user_input)
        print("Chatbot:", response)


if __name__ == "__main__":
    start_chatbot()