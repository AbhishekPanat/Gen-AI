def chatbot_response(user_input):
    user_input = user_input.lower()

    # hello / hi  -> "Hello! How can I help you?"
    # python      -> "Python is a programming language."
    # genai       -> "GenAI is used to generate new content."
    # bye         -> "Goodbye! Have a great day."
    # anything else -> "Sorry, I don't understand that."

    return "Sorry, I don't understand that."


print("Welcome to Python Chatbot!")
print("Type 'bye' to exit.")

while True:
    question = input("You: ")
    answer = chatbot_response(question)
    print("Bot:", answer)
    if "bye" in question.lower():
        break
