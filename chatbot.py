def chatbot():
    print("Hello! I'm your chatbot 🤖. Type 'bye' to exit.")
    while True:
        user_input = input("You: ").lower()
        if user_input == "bye":
            print("Bot: Goodbye! 👋")
            break
        elif "hello" in user_input:
            print("Bot: Hi there! How can I help you?")
        elif "how are you" in user_input:
            print("Bot: I'm just code, but I'm doing great!")
        else:
            print("Bot: Sorry, I don't understand that.")

if __name__ == "__main__":
    chatbot()
