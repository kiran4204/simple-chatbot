"""A simple rule-based chatbot.

It looks for keywords in what you type and replies with a matching response.
If no keyword matches, it gives a default reply.
"""

import re

# Each rule is (list of keywords, reply). The first rule with a matching keyword wins.
RULES = [
    (["hello", "hi", "hey"], "Hello! How can I help you today?"),
    (["help"], "I can answer simple questions. Try saying hello, asking my name, or saying bye."),
    (["name"], "I'm a simple rule-based chatbot."),
    (["how are you"], "I'm just a program, but I'm doing fine. Thanks for asking!"),
    (["time"], "I don't have a clock, but your computer does!"),
    (["bye", "goodbye", "exit"], "Goodbye! Have a great day."),
]

DEFAULT_REPLY = "Sorry, I don't understand that yet. Type 'help' to see what I can do."


def get_reply(message):
    """Return the reply for a message, based on the first matching keyword."""
    text = message.lower().strip()

    for keywords, reply in RULES:
        for keyword in keywords:
            # Match whole words only, so "hi" does not match "this".
            if re.search(r"\b" + re.escape(keyword) + r"\b", text):
                return reply

    return DEFAULT_REPLY


def main():
    print("Chatbot started. Type 'bye' to quit.")

    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print("Bot:", reply)

        if reply.startswith("Goodbye"):
            break


if __name__ == "__main__":
    main()
