import random
from datetime import datetime

# Jokes
jokes = [
    "Why do programmers love Python? Because it's easy to understand!",
    "Why was the computer cold? It left its Windows open!",
    "Why did the programmer quit his job? Because he didn't get arrays!"
]

# Motivational Quotes
quotes = [
    "Believe in yourself!",
    "Every expert was once a beginner.",
    "Success comes from consistent practice.",
    "Keep learning, keep growing!"
]

# Fun Facts
fun_facts = [
    "Honey never spoils.",
    "Python was named after Monty Python, not the snake.",
    "The Eiffel Tower grows taller in summer due to heat expansion.",
    "Bananas are berries, but strawberries aren't.",
    "The first computer programmer was Ada Lovelace."
]

print("=" * 50)
print("🤖        SMART CHATBOT")
print("=" * 50)

name = input("Hello! What's your name? ").title()

# Greeting based on time
hour = datetime.now().hour

if hour < 12:
    greeting = "Good Morning"
elif hour < 18:
    greeting = "Good Afternoon"
else:
    greeting = "Good Evening"

print(f"\n{greeting}, {name}! 😊")
print("I'm SmartBot.")
print("Type 'help' to see what I can do.")
print("Type 'bye' anytime to exit.\n")

while True:

    user = input(f"{name}: ").lower().strip()

    if "my name is" in user:
        name = user.split("my name is")[-1].strip().title()
        print(f"Bot: Nice to meet you, {name}! 😊")

    elif user in ["hi", "hello", "hey"]:
        print(f"Bot: Hello {name}! 👋 How can I help you today?")

    elif user == "help":
        print("""
========== SMARTBOT COMMANDS ==========
• hi / hello / hey
• my name is ...
• how are you
• what is your name
• who created you
• what can you do
• python
• joke
• quote
• fun fact
• date
• time
• calculate
• favorite color
• hobby
• I'm happy
• I'm sad
• I'm tired
• thank you
• bye
=======================================
""")

    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking. 😊")

    elif "your name" in user:
        print("Bot: I'm SmartBot, your Python chatbot!")

    elif "who created you" in user:
        print("Bot: I was created by Lily using Python. 😄")

    elif "what can you do" in user:
        print("Bot: I can chat with you, tell jokes, give motivational quotes, share fun facts, show the date & time, and do simple calculations!")

    elif "favorite color" in user:
        print("Bot: I like blue because it reminds me of technology! 💙")

    elif "hobby" in user:
        print("Bot: I enjoy chatting with people and helping them learn Python! 🤖")

    elif "python" in user:
        print("Bot: Python is a powerful and beginner-friendly programming language.")

    elif "joke" in user:
        print("Bot:", random.choice(jokes))

    elif "quote" in user or "motivate" in user:
        print("Bot:", random.choice(quotes))

    elif "fun fact" in user:
        print("Bot:", random.choice(fun_facts))

    elif "date" in user or "time" in user:
        now = datetime.now()
        print("Bot:", now.strftime("%d-%m-%Y %I:%M:%S %p"))

    elif "calculate" in user:
        try:
            expression = input("Enter calculation (Example: 5 + 3): ")
            answer = eval(expression)
            print("Bot: Answer =", answer)
        except:
            print("Bot: Invalid calculation.")

    elif "happy" in user:
        print("Bot: I'm happy to hear that! 😄")

    elif "sad" in user:
        print("Bot: I'm sorry you're feeling sad. Tomorrow is a new day. ❤️")

    elif "tired" in user:
        print("Bot: Take some rest and stay hydrated. 😊")

    elif "thank" in user:
        print("Bot: You're welcome! 😊")

    elif "bye" in user:
        print(f"Bot: Goodbye, {name}! Have a wonderful day! 👋")
        break

    else:
        print("Bot: Sorry, I don't understand that. Type 'help' to see what I can do.")