import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import re
import pickle
import os

# ── 1. Load Dataset ───────────────────────────────────────────────────────────
# Download IMDB Dataset from:
# https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews
# Place the file "IMDB Dataset.csv" in the backend/ folder

print("Loading dataset...")
df = pd.read_csv("IMDB Dataset.csv")
print(f"Dataset shape: {df.shape}")
print(df['sentiment'].value_counts())

# ── 2. Preprocessing ──────────────────────────────────────────────────────────
def clean_text(text):
    text = re.sub(r'<.*?>', '', text)          # remove HTML tags
    text = re.sub(r'[^a-zA-Z\s]', '', text)   # remove special chars
    text = text.lower().strip()                 # lowercase
    return text

print("\nCleaning text...")
df['cleaned'] = df['review'].apply(clean_text)
df['label'] = df['sentiment'].map({'positive': 1, 'negative': 0})

# ── 3. Split ──────────────────────────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    df['cleaned'], df['label'], test_size=0.2, random_state=42
)
print(f"Train: {len(X_train)} | Test: {len(X_test)}")

# ── 4. TF-IDF Vectorizer ─────────────────────────────────────────────────────
print("\nFitting TF-IDF vectorizer...")
vectorizer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2), stop_words='english')
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf  = vectorizer.transform(X_test)

# ── 5. Train Model ────────────────────────────────────────────────────────────
print("Training Logistic Regression model...")
model = LogisticRegression(max_iter=1000, C=1.0)
model.fit(X_train_tfidf, y_train)

# ── 6. Evaluate ───────────────────────────────────────────────────────────────
y_pred = model.predict(X_test_tfidf)
acc = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {acc * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['Negative', 'Positive']))

# ── 7. Save Model & Vectorizer ────────────────────────────────────────────────
os.makedirs("model", exist_ok=True)
with open("model/model.pkl", "wb") as f:
    pickle.dump(model, f)
with open("model/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("\nModel saved to model/model.pkl")
print("Vectorizer saved to model/vectorizer.pkl")
print("\nDone! Now run: python app.py")
