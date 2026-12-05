print("====PYTHON CHATBOT====")

#dictionaries to store intents and responses
greeting={
    "hello": "Hello! How can I assist you today?",
    "hi": "Hi there! How can I help you?",
}

programming={
    "what is python?": "Python is a programming language.",
    "what is ai?": "AI means Artificial Intelligence.",
    "what is C++?": "C++ is a general-purpose programming language.",
    "what is java?": "Java is a high-level programming language.",
}

ai={
    "what is machine learning?": "Machine learning is a subset of AI that allows systems to learn and improve from experience without being explicitly programmed.",
    "what is deep learning?": "Deep learning is a subset of machine learning that uses neural networks with many layers to analyze complex data.",
}

general={
    "what is your name?": "My name is Chatbot.",
    "how are you?": "I'm just a program, but I'm functioning as expected!",
    "what can you do?": "I can answer questions about programming, AI, and general knowledge.",
}


#identify intent and generate response
def chatbot_response(user):

    if user in ["hello", "hi","hey"]:
        intent="greeting"
    elif user in ["what is python?", "what is C++?", "what is java?"]:
        intent="programming"
    elif user in ["what is machine learning?", "what is deep learning?"]:
        intent="ai"
    elif user in ["what is your name?", "how are you?", "what can you do?"]:
        intent="general"
    else:
        intent="unknown"

    #nested if-elif-else
    if intent=="unknown":
        return "I'm sorry, I don't understand. Can you please rephrase?"
    elif intent=="greeting":
        return greeting[user]
    elif intent=="programming":
        return programming[user]
    elif intent=="ai":
        return ai[user]
    elif intent=="general":
        return general[user]

#function2: start chatbot
def start_chatbot():
    print("Welcome to the Python Chatbot! Type 'exit' to end the chat.")
    while True:
        try:
            user_input = input("You: ").lower()
            if user_input == "exit":
                print("Chatbot: Goodbye!")
                break
            response = chatbot_response(user_input)
            print("Chatbot:", response)

            #session state management
            if user_input in ["hello", "hi","hey"]:
                previous_intent="greeting"
            elif user_input in ["what is python?", "what is C++?", "what is java?","what is ai?"]:
                previous_intent="programming"
            elif user_input in ["what is machine learning?", "what is deep learning?"]:
                previous_intent="ai"
            elif user_input in ["what is your name?", "how are you?", "what can you do?"]:
                previous_intent="general"

        except Exception:
            print("An error occurred. Please try again.")

#main function
start_chatbot()                    