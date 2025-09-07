def chatbot_reply(user_input):
    user_input = user_input.lower()
    
    if user_input in ["hi", "hello"]:
        return "Hi! Nice to meet you."
    elif user_input in ["how are you", "how's it going"]:
        return "I'm good, thanks! How about you?"
    elif user_input in ["i'm good", "i'm fine"]:
        return "That's great! What's your name?"
    elif user_input.startswith("my name is"):
        return "Nice to meet you, " + user_input[11:] + "!"
    elif user_input in ["what do you do", "what's your hobby"]:
        return "I like chatting and learning new things. What about you?"
    elif user_input in ["i like sports", "i like music", "i like coding"]:
        return "Cool! That sounds fun."
    elif user_input in ["thank you", "thanks"]:
        return "You're welcome!"
    elif user_input in ["bye", "goodbye"]:
        return "Goodbye! It was nice talking to you."
    else:
        return "I don't understand."

while True:
    user_input = input("You: ")
    reply = chatbot_reply(user_input)
    print("Bot:", reply)
    
    if user_input.lower() in ["bye", "goodbye"]:
        break