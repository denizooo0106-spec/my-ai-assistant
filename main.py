print("Welcome to My AI Assistant!")

while True:
    user = input("\nYou: ").lower()

    if user == "hello":
        print("AI: Hello! How can I help you?")

    elif user == "time":
        print("AI:", datetime.datetime.now().strftime("%H:%M:%S"))

    elif user == "help":
        print("AI: Commands: hello, time, help, exit")

    elif user == "exit":
        print("AI: Goodbye!")
        break

    else:
        print("AI: I don't understand that yet.")
