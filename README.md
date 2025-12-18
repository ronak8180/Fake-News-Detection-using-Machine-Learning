# Fake or Real News Detection 🕵️‍♂️📰

Hey there! Welcome to my Fake News Detection project. I built this web application to help identify whether a news article is likely real or fake using Machine Learning.

In a world full of misinformation, having a tool to double-check news credibility is super handy. This project uses a trained **XGBoost** model to analyze text and give you a prediction instantly.

## 🚀 How It Works

It's pretty straightforward:
1.  **Enter Text**: You paste a news article or headline into the text box on the website.
2.  **Analysis**: The app cleans up the text (removes junk like URLs, punctuation, and extra spaces) and processes it using NLP techniques (like removing stopwords and lemmatization).
3.  **Prediction**: The model (which I trained on thousands of news articles) looks at the words and patterns to decide if it's "Real" or "Fake".
4.  **Result**: You get an immediate answer!

## 🛠️ Tech Stack

I used some cool technologies to build this:
*   **Python**: The core language.
*   **Flask**: A robust web framework to serve the app and API.
*   **Machine Learning**:
    *   **XGBoost**: For the high-performance classification model.
    *   **Scikit-Learn**: For vectorizing text (CountVectorizer) and model tools.
    *   **NLTK**: For Natural Language Processing (cleaning text, stopwords, lemmatizer).
*   **Pandas & NumPy**: For data handling during training.
*   **HTML/CSS/JS**: For the frontend interface.

## 🏃‍♂️ How to Run This Project

If you want to run this locally on your machine, just follow these steps:

### 1. Install Dependencies
Make sure you have Python installed. You'll need the libraries I used. You can install them via pip:

```bash
pip install flask pandas numpy nltk scikit-learn xgboost
```

### 2. Download NLTK Data (First Time Only)
The app needs some language data. The code handles this automatically, but just so you know, it downloads 'stopwords' and 'wordnet'.

### 3. Run the App
Open your terminal in the project folder and run:

```bash
python app.py
```

You should see the server start up (usually at `http://127.0.0.1:5000`).

### 4. Train the Model (Optional)
I've already included the trained `model.pkl` and `vectorizer.pkl`. But if you want to retrain it yourself with new data:
1.  Place your `True.csv` and `Fake.csv` datasets in a folder named `archive (2)/` inside `Data/`.
2.  Run `python train_model.py`.

## 📁 Project Structure

*   `app.py`: The main Flask application definition.
*   `train_model.py`: The script to preprocess data and train the AI.
*   `templates/`: Contains the HTML files for the website.
*   `static/`: Styling and scripts.
*   `model.pkl` & `vectorizer.pkl`: The "brains" of the project (saved model files).

---
*Created by Ronak Waghmare*
