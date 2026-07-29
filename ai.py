from ollama import chat

while True:
    prompt = input("Enter your prompt: ")
    response = chat(
        model='llama3.2:3b',
        messages=[{'role': 'user', 'content': prompt}],
    )

    if prompt == "exit":
        break
    elif prompt == "":
        print("Please enter a prompt.")
    else:
        print(response.message.content)