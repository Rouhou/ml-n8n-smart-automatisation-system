import joblib

vectorizer = joblib.load("app/ml/vectorizer.pkl")
model = joblib.load("app/ml/classifier.pkl")

def predict_message(text: str):
    text_vectorized = vectorizer.transform([text])
    prediction = model.predict(text_vectorized)
    return prediction[0]