import pandas as pd
import numpy as np
import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import joblib
import os

# Download NLTK data
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

# Initialize NLTK tools
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def preprocess_text(text):
    if not isinstance(text, str):
        return ""
        
    # 1. Lowercase
    text = text.lower()
    
    # 2. Remove Reuters specific patterns (Source of overfitting)
    # Matches "washington (reuters) - " or "(reuters) - " at start
    text = re.sub(r'^.*?\(reuters\) - ', '', text)
    
    # 3. Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    
    # 3. Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # 4. Remove numbers
    text = re.sub(r'\d+', '', text)
    
    # 5. Remove extra whitespace
    text = text.strip()
    
    # 6. Tokenize and remove stopwords
    tokens = [word for word in text.split() if word not in stop_words]
    
    # 7. Lemmatization
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    
    return " ".join(tokens)

def train():
    print("Loading data...")
    try:
        true_df = pd.read_csv("archive (2)/True.csv")
        fake_df = pd.read_csv("archive (2)/Fake.csv")
    except FileNotFoundError:
        print("Error: Dataset files not found in 'archive (2)/' directory.")
        return

    true_df["label"] = 1
    fake_df["label"] = 0
    
    # Drop unnecessary columns
    true_df = true_df.drop(["title", "subject", "date"], axis=1)
    fake_df = fake_df.drop(["title", "subject", "date"], axis=1)
    
    # Combine datasets
    df = pd.concat([true_df, fake_df], axis=0)
    
    # Shuffle dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    print("Preprocessing text... (This might take a while)")
    df['clean_text'] = df['text'].apply(preprocess_text)
    
    X = df['clean_text']
    y = df['label']
    
    print("Vectorizing...")
    # Using 5000 max features as per the original notebook
    cv = CountVectorizer(max_features=5000)
    X_bow = cv.fit_transform(X).toarray()
    
    print("Training Model...")
    # Using XGBClassifier as in the notebook
    model = XGBClassifier(
        n_estimators=100,
        max_depth=5,
        use_label_encoder=False,
        eval_metric='logloss',
        n_jobs=-1  # Use parallel processing
    )
    
    model.fit(X_bow, y)
    
    print("Saving artifacts...")
    joblib.dump(model, "model.pkl")
    joblib.dump(cv, "vectorizer.pkl")
    print("Done! model.pkl and vectorizer.pkl saved.")

if __name__ == "__main__":
    train()
