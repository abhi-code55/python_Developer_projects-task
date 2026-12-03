def chatbot():
    print("=" * 40)
    print("      Welcome to Friendly Chatbot")
    print("Type 'bye' to end the chat.")
    print("=" * 40)
    while True:
        user = input("You: ")
        reply, end = respond(user)
        print(reply)
        if end:
            break

def respond(user_input: str):
    """Return (reply, end_flag) for a given user_input.
    end_flag is True when the conversation should end 
    (user said 'bye').
    """    
    user = user_input.lower().strip()

    if user == "hello":
        return "Bot: Hi!", False
    if user == "good morning":
        return "Bot: Good morning! Have a great day!", False
    if user == "how are you":
        return "Bot: I'm fine, thanks!", False
    if user == "what is your name":
        return "Bot: My name is Friendly ChatBot.", False
    if user == "good evening":
        return "Bot: Good evening!", False
    if user == "thank you":
        return "Bot: You're welcome!", False
    if user == "bye":
        return "Bot: Goodbye!", True
    return "Bot: Sorry, I don't understand that.", False

def main():
    chatbot()

if __name__ == "__main__":
    main()