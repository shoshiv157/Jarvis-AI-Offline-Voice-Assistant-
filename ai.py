from ollama import chat

messages = []

def ask_ai(user_input):
    messages.append({
        "role": "user",
        "content": user_input
    })

    response = chat(
        model="qwen3:4b",
        messages=messages
    )

    reply = response.message.content

    messages.append({
        "role": "assistant",
        "content": reply
    })

    return reply