# AI_Chatbot.py
A rule-based AI chatbot in Python using regex intent matching — lightweight, dependency-free, and easily extensible.

# AI Chatbot 🤖

A simple **rule-based chatbot** built in Python. It matches user input against a set of predefined intents (keywords/phrases) and replies with a relevant response. This project is a great starting point for understanding how chatbots work before moving on to machine-learning-based or LLM-based bots.

---

## Features

- **Intent matching** using regex word-boundary matching (avoids false positives like `"hi"` matching inside `"history"`)
- **Randomized responses** for variety, even for the same intent
- **Case-insensitive & whitespace-tolerant** input handling
- **Graceful exit handling** — supports `bye`, `exit`, `quit`, and `Ctrl+C` / `Ctrl+D`
- **Easily extendable** — add new intents without touching the core logic
- Built using **only Python's standard library** (`re`, `random`) — no external dependencies

---

## How It Works

The chatbot's "knowledge" is stored in a dictionary called `self.intents`. Each intent has:

| Key | Description |
|---|---|
| `triggers` | List of words/phrases that activate this intent |
| `responses` | List of possible replies (one is chosen at random) |

**Example:**
```python
"greeting": {
    "triggers": ["hi", "hello", "hey"],
    "responses": [
        "Hello! How can I help you today?",
        "Hi there! What can I do for you?",
    ],
}
```

When you type a message, the bot:
1. Normalizes your input (lowercase + trim whitespace)
2. Loops through all intents and checks if any trigger word/phrase appears (as a whole word) in your message
3. Returns a random response from the first matching intent
4. If nothing matches, returns a random fallback ("I'm sorry, I didn't understand that...")

---

## Supported Intents

| Intent | Example triggers | Sample response |
|---|---|---|
| Greeting | `hi`, `hello`, `hey` | "Hello! How can I help you today?" |
| Wellbeing | `how are you` | "I'm just a program, but I'm here to assist you!" |
| Identity | `who are you`, `what's your name` | "I'm an AI chatbot created to assist you." |
| Motivation | `motivate me` | "Believe in yourself! You are capable of amazing things." |
| Quote | `quote` | "The only limit to our realization of tomorrow is our doubts of today." |
| Joke | `tell me a joke`, `joke` | "Why did the computer go to the doctor? Because it caught a virus!" |
| Capabilities | `what can you do` | "I can answer questions, share information, and even tell jokes!" |
| Define Python | `what is python` | "Python is a high-level programming language..." |
| Define AI | `what is ai` | "AI refers to the simulation of human intelligence in machines." |
| Define ML | `what is ml` | "Machine learning is a subset of AI that enables systems to learn..." |
| Define DL | `what is dl` | "Deep learning uses neural networks to model complex patterns..." |
| Learn AI | `how to learn ai` | "Start with Python, then math for ML, then data handling..." |
| Thanks | `thanks`, `thank you` | "You're welcome! Happy to help. 😊" |

---

## Requirements

- Python 3.9+ (uses built-in type hints like `dict[str, list[str]]`)
- No external libraries required

---

## Installation & Usage

1. Clone or download this repository.
2. Run the chatbot:
   ```bash
   python chatbot.py
   ```
3. Start chatting! Type `bye`, `exit`, or `quit` to end the conversation.

**Example session:**
```
AI Chatbot: Welcome! How can I assist you today?
AI Chatbot: Type 'bye', 'exit', or 'quit' to end the chat.

You: hi
AI Chatbot: Hi there! What can I do for you?

You: what is ai
AI Chatbot: AI, or Artificial Intelligence, refers to the simulation of human intelligence in machines.

You: bye
AI Chatbot: Goodbye! Have a great day!
```

---

## Project Structure

```
.
├── chatbot.py      # Main chatbot class and logic
└── README.md       # Project documentation
```

---

## Code Overview

| Component | Purpose |
|---|---|
| `ChatBot.__init__` | Sets up the bot's name, exit words, intents, and default responses |
| `ChatBot._matches` | Internal helper — checks if a trigger word/phrase appears in the text using regex word boundaries |
| `ChatBot.get_response` | Core logic — matches user input to an intent and returns a response |
| `ChatBot.is_exit` | Checks if the user typed an exit word |
| `ChatBot.run` | Runs the main input/output conversation loop |

---

## Extending the Chatbot

To add a new intent, simply add a new entry to `self.intents` in `__init__`:

```python
"weather": {
    "triggers": ["weather", "how's the weather"],
    "responses": [
        "I can't check live weather yet, but I hope it's sunny where you are!"
    ],
},
```

No other code needs to change — `get_response` automatically picks up new intents.

---

## Limitations

- This is a **rule-based** bot, not an AI/ML model — it can only respond to exact trigger words/phrases it knows about.
- If multiple intents could match a message, only the **first matching intent** (in dictionary order) is used.
- No memory of previous messages (no conversational context).

## License

Free to use and modify for learning purposes.

## Author

Syed Hunain
