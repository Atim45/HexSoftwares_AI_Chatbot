from flask import Flask, request, jsonify
from intents import get_response
from datetime import datetime

app = Flask(__name__)

# Home Route
@app.route('/')
def home():
    return "AI Chatbot Backend Running Successfully"


# Chat Route
@app.route('/chat', methods=['POST'])
def chat():

    try:

        # Get JSON data from request
        data = request.get_json()

        # Extract user message safely
        user_message = data.get("message", "")

        # Get chatbot response
        bot_response = get_response(user_message)

        # Return JSON response
        return jsonify({
            "response": bot_response,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        })

    except Exception as e:

        # Handle errors gracefully
        return jsonify({
            "response": f"Server Error: {str(e)}"
        }), 500


# Run Flask App
if __name__ == '__main__':
    app.run(debug=True)