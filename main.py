from ai import ask_ai

print("🤖 Jarvis is online! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Jarvis: Goodbye!")
        break

    reply = ask_ai(user_input)

    print(f"\nJarvis: {reply}\n")