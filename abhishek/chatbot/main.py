"""

First Appoarch: Using if, elif and else with trying to matching the word into string.

    # if user_input in "Hello! How can I help you?":
    #     return "Hello! How can I help you?"
    # elif user_input in "Python is a programming language.":
    #     return "Python is a programming language."
    # elif user_input in "GenAI is used to generate new content.":
    #     return "GenAI is used to generate new content."
    # elif user_input in "Goodbye! Have a great day.":
    #     return "Goodbye! Have a great day."
    # else:
    #     return "Sorry, I don't understand that."


    # hello / hi  -> "Hello! How can I help you?"
    # python      -> "Python is a programming language."
    # genai       -> "GenAI is used to generate new content."

    # bye         -> "Goodbye! Have a great day."
    # anything else -> "Sorry, I don't understand that."

    # return "Sorry, I don't understand that."

Second Appoarch: Creating a pattern and finding whose word into sentence and 
                 using inbuild function to identify the score of how close it is and 
                 based on that it will choose the group give the response.

"""

import difflib

intents = {
    "greeting": {
        "patterns": ["hello", "hi", "hey", "good morning"],
         "response": "Hello! How can I help you?"
    },
    "python": {
        "patterns": ['python', 'program','programming', 'language'],
        "response": "Python is a programming language."
    },
    "genai": {
        "patterns": ['genai', 'ai', 'gen', 'content', 'generate'],
        "response": "GenAI is used to generate new content."
    },
    "bye": {
        "patterns": ["bye", "goodbye"],
        "response": "Goodbye! Have a great day.",
    }
}

def chatbot_response(user_input):
    user_input = user_input.lower().strip()
    response = "Sorry, I don't understand that."
    h_score = 0.0

    for intent, data in intents.items():
        for pattern in data['patterns']:
            sent_score = difflib.SequenceMatcher(None, pattern, user_input).ratio()

            word_scores = [
                difflib.SequenceMatcher(None, pattern, word).ratio()
                for word in user_input.split()
            ]

            best_word_score = max(word_scores) if word_scores else 0

            score = max(sent_score, best_word_score)

            if score > h_score and score >= 0.75:
                h_score = score
                response = data['response']

    return response




print("Welcome to Python Chatbot!")
print("Type 'bye' to exit.")

while True:
    question = input("You: ")
    answer = chatbot_response(question)
    print("Bot:", answer)
    if "bye" in question.lower():
        break
