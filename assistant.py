import datetime
import webbrowser
import pyjokes
import os

def greet():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        return "Good Morning! I am your AI Assistant. How can I help you?"
    elif 12 <= hour < 18:
        return "Good Afternoon! I am your AI Assistant. How can I help you?"
    else:
        return "Good Evening! I am your AI Assistant. How can I help you?"

def save_history(user_input, response):
    with open(r"D:\ai assistant\chat_history.txt", "a") as f:
        time = datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p")
        f.write(f"[{time}] You: {user_input}\n")
        f.write(f"[{time}] Assistant: {response}\n")
        f.write("-" * 50 + "\n")

def respond(user_input):
    user_input = user_input.lower().strip()

    if user_input in ["hello", "hi", "hey"]:
        return "Hello! How can I help you?"

    elif "time" in user_input:
        time = datetime.datetime.now().strftime("%I:%M %p")
        return f"Current time is {time}"

    elif "date" in user_input:
        date = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {date}"

    elif "joke" in user_input:
        return pyjokes.get_joke()

    elif "open youtube" in user_input:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube..."

    elif "open google" in user_input:
        webbrowser.open("https://www.google.com")
        return "Opening Google..."

    elif "help" in user_input:
        return """I can help you with:
- hello / hi / hey
- what is the time
- what is the date
- tell me a joke
- open youtube
- open google
- bye / exit / quit"""

    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day!"

    else:
        return "I'm not sure about that. Type 'help' to see what I can do!"

# Main chat loop
print(greet())
while True:
    user_input = input("You: ")
    response = respond(user_input)
    print(f"Assistant: {response}")
    save_history(user_input, response)
    if user_input.lower() in ["bye", "exit", "quit"]:
        break

print("Chat history saved to chat_history.txt")