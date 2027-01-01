
# CodeAlpha - Task 4: Basic Chatbot

def chatbot():
    print("Chatbot: Hello! Welcome to my chatbot.")
    print("Chatbot: You can type 'hello', 'how are you', or 'bye'.")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Chatbot: Hi! How can I help you?")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks! How are you?")

        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a nice day.")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")

# Start the chatbot
chatbot()
