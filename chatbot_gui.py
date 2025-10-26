import tkinter as tk
from tkinter import scrolledtext
import random

# Embedded intents data
intents = [
    {
        "tag": "greeting",
        "patterns": ["Hi", "Hello", "Hey", "Good morning", "Good evening"],
        "responses": ["Hello! How can I assist you today?", "Hi there! What can I do for you?"]
    },
    {
        "tag": "account_help",
        "patterns": ["I need help with my account", "Account issue", "Problem with account"],
        "responses": ["Sure, I can help you with your account. What seems to be the problem?"]
    },
    {
        "tag": "payment_issue",
        "patterns": ["Payment failed", "Issue with payment", "Can't make payment"],
        "responses": ["I'm sorry to hear that. Can you provide more details about the payment issue?"]
    },
    {
        "tag": "goodbye",
        "patterns": ["Bye", "Goodbye", "See you", "Exit"],
        "responses": ["Goodbye! Have a great day!", "See you soon!"]
    }
]

# Chatbot response logic
def get_response(user_input):
    for intent in intents:
        for pattern in intent["patterns"]:
            if pattern.lower() in user_input.lower():
                return random.choice(intent["responses"])
    return "I'm sorry, I didn't understand that."

# GUI logic
def send_message():
    user_input = entry.get()
    chat_window.insert(tk.END, "You: " + user_input + "\n")
    response = get_response(user_input)
    chat_window.insert(tk.END, "Bot: " + response + "\n")
    entry.delete(0, tk.END)

# Create GUI window
window = tk.Tk()
window.title("Customer Support Chatbot")

chat_window = scrolledtext.ScrolledText(window, wrap=tk.WORD, width=50, height=20)
chat_window.pack(padx=10, pady=10)

entry = tk.Entry(window, width=40)
entry.pack(padx=10, pady=5)

send_button = tk.Button(window, text="Send", command=send_message)
send_button.pack(pady=5)

window.mainloop()