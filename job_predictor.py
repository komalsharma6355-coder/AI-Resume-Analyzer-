import joblib
import numpy as np

# Load model
model = joblib.load("models/resume_model.pkl")
tfidf = joblib.load("models/tfidf.pkl")
encoder = joblib.load("models/label_encoder.pkl")


def predict_job_role(resume_text):

    vector = tfidf.transform([resume_text])

    prediction = model.predict(vector)

    probabilities = model.predict_proba(vector)

    confidence = np.max(probabilities) * 100

    role = encoder.inverse_transform(prediction)

    return role[0], confidence