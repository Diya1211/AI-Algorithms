import random

# Embedded intents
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

# Console interaction
if __name__ == "__main__":
    print("🤖 Chatbot is running. Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break
        response = get_response(user_input)
        print("Bot:", response)