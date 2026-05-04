def Chatbot():
     while True:
        user_inp=input("You: ").lower()  
        if user_inp=="hello":
            print("Chatbot: Hi!")
        elif user_inp=="how are you?":
            print("Chatbot: I'm fine, thank you!")
        elif user_inp=="bye":
            print("Chatbot: Goodbye!")
            break
        else:
         print("I don't understand!")
         
print("Enter Hello, How are you? for chatbot to respond and to exit enter Bye!")
Chatbot()
