print("====================================")
print("      Welcome to Basic Chatbot")
print("====================================")
print("Type 'bye' to exit the chatbot.\n")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi! Nice to meet you.")

    elif user == "hi":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I'm fine, thanks for asking!")

    elif user == "what is your name":
        print("Bot: I am a Python Chatbot.")

    elif user == "who created you":
        print("Bot: I was created by Sadik Khan for the CodeAlpha Internship.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")