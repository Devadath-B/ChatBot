from groq import Groq

API_KEY = "" # REPLACE WIT GROQ API KEY

client = Groq(api_key=API_KEY)

messages = [
    {
        "role": "system",
        "content": "You are a helpful and friendly AI assistant."
    }
]

print("🤖 Groq Chatbot")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye! 👋")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )

        reply = response.choices[0].message.content

        print(f"\nBot: {reply}\n")

        messages.append({
            "role": "assistant",
            "content": reply
        })

    except Exception as e:
        print(f"\n❌ Error: {e}\n")
