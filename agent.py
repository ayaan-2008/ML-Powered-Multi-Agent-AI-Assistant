import joblib

model = joblib.load("intent_model.pkl")

while True:
    command = input("\nEnter Command: ")

    if command.lower() == "exit":
        break

    intent = model.predict([command])[0]

    print("Detected Intent:", intent)

    # Browser Agent
    if intent == "browser":
        print("Browser Agent Activated")

    # Math Agent
    elif intent == "math":
        print("Math Agent Activated")

    # File Agent
    elif intent == "file":
        print("File Agent Activated")

    # Chat Agent
    else:
        print("Chat Agent Activated")