from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = BASE_DIR / "data" / "message.csv"

# Charger dataset
data = pd.read_csv(DATA_PATH)

# Supprimer lignes vides
data = data.dropna()

# Vérifier colonnes
print("Aperçu dataset :")
print(data.head())

X = data["message"]
y = data["category"]

# Vectorisation
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Modèle
model = LogisticRegression(max_iter=1000)
model.fit(X_vectorized, y)

# Sauvegarde
joblib.dump(vectorizer, "app/ml/vectorizer.pkl")
joblib.dump(model, "app/ml/classifier.pkl")

print("Modèle entraîné et sauvegardé")