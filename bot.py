import random

print("Customer Support Bot ")
print("Type 'exit' to end the chat")

while True:

    user = input("You: ").lower()

    if user == "exit":
        print("Bot: Thank you for contacting support!")
        break

    elif "hello" in user or "hi" in user:
        print("Bot: Hello! How can I assist you today?")

    elif "order" in user:
        print("Bot: Please provide your Order ID so I can check the status.")

    elif "refund" in user:
        print("Bot: Refunds Take 5-7 business days. to process ")

    elif "cancel order" in user:
        print("Bot: You can cancel your order within 24 hours of purchase.")

    elif "delivery" in user:
        print("Bot: Delivery usually takes 3-5 business days.")

    elif "contact" in user:
        print("Bot: You can contact support at support@company.com")

    elif "thank" in user:
        print("Bot: You're welcome! Happy to help ")

    else:
        responses = [
            "I'm sorry, I didn't understand that.",
            "Could you please Explain again as i didnt catch that?",
            "Our support team can help you with that."
        ]

        print("Bot:", random.choice(responses))