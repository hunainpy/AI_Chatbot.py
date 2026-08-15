#AI-CHATBOT
import re
import random


class ChatBot:
    """A simple rule-based chatbot that matches user input to intents."""

    def __init__(self, name: str = "AI Chatbot") -> None:
        self.name = name
        self.exit_words = {"bye", "exit", "quit"}

        # Each intent has: a list of trigger phrases, and a list of
        # possible responses (chosen randomly for variety).
        self.intents: dict[str, dict[str, list[str]]] = {
            "greeting": {
                "triggers": ["hi", "hello", "hey"],
                "responses": [
                    "Hello! How can I help you today?",
                    "Hi there! What can I do for you?",
                ],
            },
            "wellbeing": {
                "triggers": ["how are you"],
                "responses": ["I'm just a program, but I'm here to assist you!"],
            },
            "identity": {
                "triggers": ["who are you", "what's your name", "what is your name"],
                "responses": ["I'm an AI chatbot created to assist you."],
            },
            "motivation": {
                "triggers": ["motivate me"],
                "responses": ["Believe in yourself! You are capable of amazing things."],
            },
            "quote": {
                "triggers": ["quote"],
                "responses": [
                    "The only limit to our realization of tomorrow is our doubts of today."
                ],
            },
            "joke": {
                "triggers": ["tell me a joke", "joke"],
                "responses": [
                    "Why did the computer go to the doctor? Because it caught a virus!"
                ],
            },
            "capabilities": {
                "triggers": ["what can you do"],
                "responses": ["I can answer questions, share information, and even tell jokes!"],
            },
            "define_python": {
                "triggers": ["what is python"],
                "responses": [
                    "Python is a high-level programming language known for its readability and versatility."
                ],
            },
            "define_ai": {
                "triggers": ["what is ai", "what is artificial intelligence"],
                "responses": [
                    "AI, or Artificial Intelligence, refers to the simulation of human intelligence in machines."
                ],
            },
            "define_ml": {
                "triggers": ["what is ml"],
                "responses": [
                    "Machine learning is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed."
                ],
            },
            "define_dl": {
                "triggers": ["what is dl"],
                "responses": [
                    "Deep learning is a subset of machine learning that uses neural networks to model complex patterns in data."
                ],
            },
            "learn_ai": {
                "triggers": ["how can someone learn ai", "how to learn ai"],
                "responses": [
                    "Start with Python, then math for ML, then data handling, then machine learning, then deep learning. Build projects along the way."
                ],
            },
            "thanks": {
                "triggers": ["thanks", "thank you"],
                "responses": ["You're welcome! Happy to help. 😊"],
            },
        }

        self.default_responses = [
            "I'm sorry, I didn't understand that. Could you rephrase?",
            "I'm not sure I follow — could you say that differently?",
        ]

    def _matches(self, trigger: str, text: str) -> bool:
        """Whole-word / phrase match using regex word boundaries."""
        pattern = r"\b" + re.escape(trigger) + r"\b"
        return re.search(pattern, text) is not None

    def get_response(self, user_input: str) -> str:
        """Return a chatbot response for the given user input."""
        text = user_input.lower().strip()

        if not text:
            return "Please type something so I can help you."

        for intent in self.intents.values():
            for trigger in intent["triggers"]:
                if self._matches(trigger, text):
                    return random.choice(intent["responses"])

        return random.choice(self.default_responses)

    def is_exit(self, user_input: str) -> bool:
        """Check if the user wants to end the conversation."""
        text = user_input.lower().strip()
        return any(self._matches(word, text) for word in self.exit_words)

    def run(self) -> None:
        """Start the chatbot conversation loop."""
        print(f"{self.name}: Welcome! How can I assist you today?")
        print(f"{self.name}: Type 'bye', 'exit', or 'quit' to end the chat.\n")

        while True:
            try:
                user_input = input("You: ")
            except (EOFError, KeyboardInterrupt):
                print(f"\n{self.name}: Goodbye!")
                break

            if self.is_exit(user_input):
                print(f"{self.name}: Goodbye! Have a great day!")
                break

            reply = self.get_response(user_input)
            print(f"{self.name}: {reply}")


if __name__ == "__main__":
    bot = ChatBot()
    bot.run()