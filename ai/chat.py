import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class ChatAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url="https://openrouter.ai/api/v1"
        )

        self.messages = [
            {
                "role": "system",
                 "content": (
                    "You are a voice assistant. "
                    "Reply in one or two short sentences. "
                    "Be concise and direct."
    )
            }
        ]

    def ask(self, user_message):

        self.messages.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        response = self.client.chat.completions.create(
            model="openai/gpt-5-mini",
            messages=self.messages,
            max_tokens=50
        )

        assistant_message = response.choices[0].message.content

        self.messages.append(
            {
                "role": "assistant",
                "content": assistant_message
            }
        )

        return assistant_message