import ollama

def ai_response(text):
    response = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': text}]
    )
    return response['message']['content']


while True:
    question = input("Ask something: ")
    answer = ai_response(question)
    print(answer)