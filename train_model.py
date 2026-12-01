import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression

print("Loading Dataset...")

# Dataset Load
df = pd.read_csv("dataset/UpdatedResumeDataSet.csv")

print(df.head())

# Features
X = df["Resume"]

# Labels
y = df["Category"]

# Encode Labels
encoder = LabelEncoder()
y = encoder.fit_transform(y)

# TF-IDF Vectorizer
tfidf = TfidfVectorizer(stop_words="english")
X = tfidf.fit_transform(X)

print("Training Model...")

# Train Model
model = LogisticRegression(max_iter=1000)
model.fit(X, y)

print("Saving Model...")

joblib.dump(model, "models/resume_model.pkl")
joblib.dump(tfidf, "models/tfidf.pkl")
joblib.dump(encoder, "models/label_encoder.pkl")

print("✅ Model Trained Successfully")