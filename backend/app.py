import pickle
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

# --- NLTK Setup ---
# Download necessary NLTK data if not already present
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    stopwords.words('english')
except LookupError:
    nltk.download('stopwords')

# --- Load Model and Vectorizer ---
try:
    with open('vectorizer.pkl', 'rb') as f:
        tfidf = pickle.load(f)
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
except FileNotFoundError:
    print("Error: 'vectorizer.pkl' or 'model.pkl' not found.")
    print("Please make sure the model files are in the same directory as app.py")
    exit()

# --- Initialize Porter Stemmer ---
ps = PorterStemmer()

# --- Preprocessing Function (from your notebook) ---
def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)
    
    y = [i for i in text if i.isalnum()]
    
    text = [i for i in y if i not in stopwords.words('english') and i not in string.punctuation]
    
    y.clear()
    y = [ps.stem(i) for i in text]
    
    return " ".join(y)

# --- Flask App Initialization ---
app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

# --- API Endpoint for Prediction ---
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get message from the POST request's JSON body
        data = request.get_json()
        message = data.get('message', '')

        if not message:
            return jsonify({'error': 'No message provided'}), 400

        # 1. Preprocess the message
        transformed_message = transform_text(message)
        
        # 2. Vectorize the message
        vector_input = tfidf.transform([transformed_message])
        
        # 3. Predict
        prediction_code = model.predict(vector_input)[0]
        prediction_text = 'SPAM' if prediction_code == 1 else 'LEGITIMATE (HAM)'
        
        # 4. Get confidence (probability)
        probability = model.predict_proba(vector_input)[0]
        confidence = max(probability) * 100
        
        # 5. Send response
        return jsonify({
            'prediction': prediction_text,
            'confidence': f'{confidence:.2f}%',
            'is_spam': bool(prediction_code == 1) # Send a boolean for easier JS logic
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# --- Main execution ---
if __name__ == '__main__':
    # Run the app on host 0.0.0.0 (accessible on your network) and port 5000
    app.run(host='0.0.0.0', port=5000, debug=True)