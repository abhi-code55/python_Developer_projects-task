import time
import random
from difflib import get_close_matches

class Chatbot:
    def __init__(self, name="Echo"):
        self.name = name
        self.memory = {}
        self.known_words = [
            "hello",
            "how are you",
            "bye",
            "joke",
            "my name is",
            "what is my name"
        ]

    def think(self, user_input: str) -> str:
        text = user_input.lower().strip()

        if not text:
            return "You're awfully quiet..."

        words = text.split()

        match words:

            # Greetings
            case ["hi"] | ["hello"] | ["hey"]:
                return random.choice([
                    "Hey there!",
                    f"Hello! I'm {self.name}.",
                    "Hi!"
                ])

            # My name is ...
            case ["my", "name", "is", name]:
                self.memory["user_name"] = name.capitalize()
                return f"Nice to meet you, {self.memory['user_name']}! I'll remember that."

            # What is my name
            case ["what", "is", "my", "name"]:
                if "user_name" in self.memory:
                    return f"You are {self.memory['user_name']}, of course!"
                return "I don't know your name yet."

            # How are you
            case ["how", "are", "you"]:
                return "I'm doing great! Thanks for asking."

            # Bye
            case ["bye"] | ["quit"] | ["exit"]:
                return "goodbye"

            # Default
            case _:
                if "joke" in text:
                    return "Why do programmers prefer dark mode? Because light attracts bugs!"
                return self._handle_confusion(text)

    def _handle_confusion(self, text):
        closest = get_close_matches(text, self.known_words, n=1, cutoff=0.6)

        if closest:
            return f"Did you mean '{closest[0]}'?"

        return random.choice([
            "I'm not sure I understand.",
            "Could you say that differently?",
            "Hmm... I didn't get that."
        ])

    def start(self):
        print(f"--- Chat with {self.name} (type 'quit' to exit) ---")

        while True:
            try:
                user = input("\nYou: ")
                reply = self.think(user)

                if reply == "goodbye":
                    print(f"{self.name}: Goodbye!")
                    break

                time.sleep(random.uniform(0.2, 0.6))
                print(f"{self.name}: {reply}")

            except KeyboardInterrupt:
                print(f"\n{self.name}: Bye!")
                break


if __name__ == "__main__":
    bot = Chatbot()
    bot.start()