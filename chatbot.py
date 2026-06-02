print("Welcome to My Rule-Based Chatbot!")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hi" or user == "hello":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. Thank you for asking!")

    elif user == "what is your name":
        print("Bot: My name is ChatBot.")

    elif user == "who created you" : 
     print("Bot: I was created using Python.")

    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions.")

    elif user == "python":
        print("Bot: Python is a popular programming language.")

    elif user == "ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "good morning":
        print("Bot: Good morning! Have a great day!")

    elif user == "good afternoon":
        print("Bot: Good afternoon!")

    elif user == "good evening":
        print("Bot: Good evening!")

    elif user == "help":
        print("Bot: You can ask me simple questions like greetings or my name.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")