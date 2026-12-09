from openai import OpenAI
client = OpenAI(api_key="open ai Api dummy")  # put openai api key here
def get_response(user_input):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content
print("Ai:awiiBot is ready to chat! Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Ai:awiiBot: Goodbye!")
        break
    response = get_response(user_input)
    print(f"Ai:awiiBot: {response}")
