print("Bot: Hello! I'm your Rule-Based AI Chatbot.")
print("Type 'exit' anytime to quit.\n")

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "hello" or user_input == "hi" or user_input == "hey":
        print("Bot: Hi there!\n")

    elif user_input == "how are you":
        print("Bot: I'm doing great!\n")

    elif user_input == "what is your name":
        print("Bot: I'm a Rule-Based AI Chatbot.\n")

    elif user_input == "thanks":
        print("Bot: You're welcome!\n")

    elif user_input == "bye" or user_input == "exit" or user_input == "quit":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: I don't understand.\n")
