import pandas as pd
import joblib
import os

from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from preprocessing import create_preprocessing_pipeline


# Charger les données
df = pd.read_csv(
    "../data/booking.csv"
)


# Supprimer les colonnes inutiles
df = df.drop(
    columns=[
        "Booking_ID",
        "date of reservation",
        "total_nights",
        "P-C",
        "P-not-C",
        "repeated",
        "room type",
        "type of meal"
    ],
    errors="ignore"
)


# Séparer les variables explicatives et la cible
X = df.drop(
    "booking status",
    axis=1
)

y = df["booking status"]


# Séparer les données
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)


# Création du pipeline
preprocessor, features = create_preprocessing_pipeline()
pipeline = Pipeline([
    (
        "preprocessor",
        preprocessor
    ),
    (
        "model",
      RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)
    )
])


# Entraînement
pipeline.fit(
    X_train,
    y_train
)


# Création du dossier models s'il n'existe pas
os.makedirs(
    "../models",
    exist_ok=True
)


# Sauvegarde du modèle
joblib.dump(
    pipeline,
    "../models/random_forest.pkl"
)


print("Entraînement terminé ✅")
print("Modèle sauvegardé dans models/random_forest.pkl")