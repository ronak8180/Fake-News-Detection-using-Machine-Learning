from flask import Flask, render_template, request, jsonify
import joblib
import re
import string
import sys
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import os

# Initialize Flask app
app = Flask(__name__)

# Initialize NLTK
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

# Load Model and Vectorizer
MODEL_PATH = "model.pkl"
VECTORIZER_PATH = "vectorizer.pkl"

model = None
vectorizer = None

def load_artifacts():
    global model, vectorizer
    if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
        try:
            model = joblib.load(MODEL_PATH)
            vectorizer = joblib.load(VECTORIZER_PATH)
            print("Model and Vectorizer loaded successfully.")
        except Exception as e:
            print(f"Error loading artifacts: {e}")
            model = None
            vectorizer = None
    else:
        print("Model or Vectorizer file not found. Please run train_model.py first.")

load_artifacts()

def preprocess_text(text):
    if not isinstance(text, str):
        return ""
    
    # Same preprocessing as training
    text = text.lower()
    
    # Remove Reuters specific patterns
    text = re.sub(r'^.*?\(reuters\) - ', '', text)
    
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = re.sub(r'\d+', '', text)
    text = text.strip()
    tokens = [word for word in text.split() if word not in stop_words]
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    return " ".join(tokens)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    global model, vectorizer
    
    if model is None or vectorizer is None:
        # Try loading again just in case it wasn't ready at startup
        load_artifacts()
        if model is None or vectorizer is None:
            return jsonify({'error': 'Model not loaded. Please ensure the server is set up correctly.'}), 500

    data = request.get_json()
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    try:
        cleaned_text = preprocess_text(text)
        print(f"DEBUG: Cleaned Text: {cleaned_text[:100]}...", file=sys.stderr)
        vectorized_text = vectorizer.transform([cleaned_text]).toarray()
        print(f"DEBUG: Vector Sum: {vectorized_text.sum()}", file=sys.stderr)
        prediction = model.predict(vectorized_text)[0]
        
        # 0 = Fake, 1 = Real (Based on training script labeling)
        result = "Real News" if prediction == 1 else "Fake News"
        confidence = "High" # Placeholder, XGBoost predict_proba can give score if needed
        
        return jsonify({'prediction': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
