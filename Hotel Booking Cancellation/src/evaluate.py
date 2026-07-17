import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# Charger les données
df = pd.read_csv(
    "/Users/client/Hotel Booking Cancellation/data/booking.csv"
)


# Supprimer les colonnes inutiles
df = df.drop(
    columns=[
        "Booking_ID",
        "date of reservation",
        "total_nights"
    ],
    errors="ignore"
)


# Séparer les variables
X = df.drop("booking status", axis=1)
y = df["booking status"]


# Même séparation que dans train.py
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)


# Charger le modèle entraîné
model = joblib.load(
    "/Users/client/Hotel Booking Cancellation/models/random_forest.pkl"
)


# Faire les prédictions
predictions = model.predict(X_test)


# Évaluation

accuracy = accuracy_score(
    y_test,
    predictions
)

print("Accuracy :", accuracy)


print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions
    )
)


print("\nConfusion Matrix:")
print(
    confusion_matrix(
        y_test,
        predictions
    )
)