import re

responses = {
    r"hi|hello|hey":              "Hello! How can I help you today?",
    r"your name":                 "I am MMITBot, your virtual assistant!",
    r"how are you":               "I'm doing great! Thanks for asking.",
    r"product|service":           "We offer laptops, phones, and accessories. What are you looking for?",
    r"price|cost|how much":       "Prices vary. Please tell me the product name.",
    r"order|track|delivery":      "Please share your order ID and I'll help you track it.",
    r"return|refund|exchange":    "We have a 30-day return policy. Contact support@mmit.com.",
    r"help|support":              "Sure! Tell me your issue and I'll assist you.",
    r"bye|goodbye|exit|quit":     "Goodbye! Have a great day!",
    r"thanks|thank you":          "You're welcome! Anything else I can help with?",
    r"hours|timing|open":         "We are open Mon-Sat, 9 AM to 6 PM.",
    r"location|address|where":    "We are located at MMIT College, Pune.",
    r"discount|offer|deal":       "Check our website for latest offers and discounts!",
    r"payment|pay|upi|card":      "We accept UPI, credit/debit cards, and net banking.",
}

def chatbot_response(user_input):
    user_input = user_input.lower()

    for pattern, reply in responses.items():

        if re.search(pattern, user_input):
            return reply

    return "Sorry, I didn't understand that. Can you rephrase?"


print("\n=== MMITBot - Customer Support Chatbot ===")

print("MMITBot: Hello! I'm here to help. Type 'bye' to exit.\n")

while True:

    user = input("You: ").strip()

    if not user:
        continue

    reply = chatbot_response(user)

    print(f"MMITBot: {reply}\n")

    if re.search(r"bye|goodbye|exit|quit", user.lower()):
        break