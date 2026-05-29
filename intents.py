import nltk
from nltk.tokenize import word_tokenize
from rapidfuzz import process

# Download tokenizer
nltk.download('punkt', quiet=True)

# Intent keywords
INTENTS = {
    "greeting": {"hi", "hello", "hey"},
    "support": {"help", "support", "problem", "issue"},
    "pricing": {"price", "pricing", "cost"},
    "goodbye": {"bye", "goodbye"}
}

# Multi-word phrase matching
GOODBYE_PHRASES = {
    "see you",
    "see ya"
}

# Responses
RESPONSES = {
    "greeting": "Hello! Welcome to our AI support assistant. How can I help you today?",

    "support": "I’m here to assist you. Please describe your issue in detail.",

    "pricing": "Our pricing details are available on the official website. Would you like package information?",

    "goodbye": "Goodbye! Have a great day."
}


def detect_intent(words, threshold=85):
    """
    Detect user intent using fuzzy matching.
    """

    best_intent = None
    best_score = 0

    for intent, keywords in INTENTS.items():

        for word in words:

            result = process.extractOne(word, keywords)

            if result:

                _, score, _ = result

                if score > best_score:
                    best_score = score
                    best_intent = intent

    if best_score >= threshold:
        return best_intent

    return None


def get_response(message):
    """
    Generate chatbot response.
    """

    # Validate input
    if not message or not str(message).strip():
        return "Please enter a valid message."

    # Normalize text
    message = str(message).lower().strip()

    # Phrase matching
    if any(phrase in message for phrase in GOODBYE_PHRASES):
        return RESPONSES["goodbye"]

    # Tokenization
    try:
        words = word_tokenize(message)
    except Exception:
        words = message.split()

    # Intent detection
    intent = detect_intent(words)

    # Return mapped response
    if intent:
        return RESPONSES[intent]

    return "I’m sorry, I didn’t fully understand that. Could you rephrase your question?"