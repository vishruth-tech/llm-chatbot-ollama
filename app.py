from openai import OpenAI

OLLAMA_BASE_URL = "http://localhost:11434/v1"

client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")

messages = [
    {"role": "system", "content": "You are a helpful AI assistant"}
]

print("🤖 Chatbot started! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    if user_input.lower() == "clear":
        messages = [{"role": "system", "content": "You are a helpful AI assistant"}]
        print("Memory cleared!")
        continue

    if user_input.lower() == "history":
        for msg in messages:
            print(msg)
        continue

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama3.2",
        messages=messages
    )

    output = response.choices[0].message.content

    print("Bot:", output)

    messages.append({"role": "assistant", "content": output})