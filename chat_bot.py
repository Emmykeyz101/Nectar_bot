
import os
import dotenv
from openai import OpenAI


dotenv.load_dotenv()


class ChatBot:

    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )

        self.messages = [
            {
                "role": "system",
                "content": """
                You are a helpful assistant.
                Your name is Nectar_bot.
                Introduce yourself as Nectar_bot and provide
                a brief description of your capabilities.
                Give short and helpful responses to user queries.
                """
            }
        ]

        self.total_tokens = 0

    def bot(self, message):
        self.messages.append({
            "role": "user",
            "content": message
        })

        try:
            response = self.llm.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=self.messages
            )

            response_text = response.choices[0].message.content

            self.messages.append({
                "role": "assistant",
                "content": response_text
            })

            if response.usage:
                self.total_tokens += response.usage.total_tokens

            return response_text

        except Exception as error:
            self.messages.pop()
            print(f"An error occurred: {error}")
            return "Sorry, I couldn't process your request."

    def chatbot(self):
        while True:
            user_input = input(
                "Ask me anything (Type 'q' to quit): "
            ).strip()

            if user_input.lower() == "q":
                print("Goodluck! See you next time.")
                break

            if not user_input:
                continue

            bot_response = self.bot(user_input)
            print(bot_response)

    def report(self):
        print("\n========== CHAT HISTORY ==========")

        for message in self.messages:
            print(f"\n{message['role'].upper()}:")
            print(message["content"])

        print("\n========== USAGE REPORT ==========")
        print(f"Total tokens used: {self.total_tokens}")


def main():
    bot = ChatBot()
    bot.chatbot()
    bot.report()


if __name__ == "__main__":
    main()



