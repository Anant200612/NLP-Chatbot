import nltk

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')
import sqlite3
import pickle

from flask import Flask, render_template, request, jsonify

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

app = Flask(__name__)

# Load trained model
model = pickle.load(open('model.pkl', 'rb'))
vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))

# Responses
responses = {

    "greeting": [
        "Hello! How can I help you?",
        "Hi there! Welcome to the AI Chatbot.",
        "Namaste! Kaise help kar sakta hoon?"
    ],

    "ai": [
        "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
        "AI is a technology that allows computers to think, learn and solve problems."
    ],

    "ml": [
        "Machine Learning is a subset of AI that learns patterns from data.",
        "ML allows systems to improve automatically through experience."
    ],

    "python": [
        "Python is a high-level programming language widely used in AI, Machine Learning and Web Development."
    ],

    "datascience": [
        "Data Science combines statistics, machine learning and data analysis to extract useful insights from data."
    ],

    "thanks": [
        "You're welcome!",
        "Glad I could help."
    ],

    "goodbye": [
        "Goodbye! Have a great day.",
        "Bye! Thanks for chatting.",
        "Phir milenge!"
    ]
}

# NLP Preprocessing
lemmatizer = WordNetLemmatizer()

def preprocess(text):

    text = text.lower()

    words = word_tokenize(text)

    stop_words = set(stopwords.words('english'))

    words = [w for w in words if w.isalnum()]

    words = [w for w in words if w not in stop_words]

    words = [lemmatizer.lemmatize(w) for w in words]

    return " ".join(words)

# Chatbot Logic
def get_response(message):

    msg = message.lower()

    # Hindi Support
    if "namaste" in msg or "hello" in msg or "hi" in msg:
        return "Namaste! Main AI chatbot hoon."

    if "kaise ho" in msg:
        return "Main bilkul theek hoon. Aap kaise ho?"

    if "ai kya hai" in msg:
        return "AI yaani Artificial Intelligence jo machines ko intelligent behavior dene me madad karti hai."

    if "machine learning kya hai" in msg:
        return "Machine Learning AI ka ek hissa hai jo data se seekhta hai."

    # NLP Processing
    processed_text = preprocess(message)

    # Intent Prediction
    intent = model.predict(
        vectorizer.transform([processed_text])
    )[0]

    return responses.get(
        intent,
        ["Sorry, I didn't understand that."]
    )[0]

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Chat API
@app.route('/chat', methods=['POST'])
def chat():

    user_message = request.json['message']

    response = get_response(user_message)

    # Save chat history
    conn = sqlite3.connect("chat_history.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chats(user_message, bot_response)
        VALUES (?, ?)
        """,
        (user_message, response)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "response": response
    })

if __name__ == '__main__':
    app.run(debug=True)