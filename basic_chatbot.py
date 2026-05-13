def chatbot():
    print("Simple Chatbot")
    print("Type 'bye' to exit.\n")
    while True:
        user = input("You: ").strip().lower()
        print("DEBUG:", user)
        if user == "hello":
            print("Chatbot: Hello there!")
        elif user == "how are you?":
            print("Chatbot: I'm fine, thanks!")
        elif user == "what's your name?":
            print("Chatbot: I'm a simple Python chatbot.")
        elif user == "bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("Sorry, I don't understand that. Try another question:")
chatbot()