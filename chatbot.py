def chatbot():
    print("🤖 Smart Bot: Hello! Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        if "hello" in user:
            print("🤖 Bot: Hi there! 😊")
        elif "how are you" in user:
            print("🤖 Bot: I'm doing great! Thanks for asking 💙")
        elif "your name" in user:
            print("🤖 Bot: I'm your Python Assistant 🤖")
        elif "bye" in user:
            print("🤖 Bot: Goodbye! Have a great day 👋")
            break
        else:
            print("🤖 Bot: Sorry, I didn't understand that 😅")

chatbot()