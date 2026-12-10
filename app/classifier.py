
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_tickets.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

def train_model(target_column, model_name):

    df = pd.read_csv(DATA_PATH)

    # Check required columns
    required = ["Ticket Subject", "Ticket Description", target_column]

    for column in required:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    # Prepare input text
    df = df.dropna(subset=required).copy()

    df["text"] = (
        df["Ticket Subject"].fillna("").astype(str)
        + " "
        + df["Ticket Description"].fillna("").astype(str)
    )

    X = df["text"]
    y = df[target_column].astype(str)

    # Split data into training and testing
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Build classification pipeline
    model = Pipeline([
        ("tfidf", TfidfVectorizer(
            max_features=10000,
            ngram_range=(1, 2),
            stop_words="english"
        )),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ))
    ])

    # Train
    model.fit(X_train, y_train)

    # Evaluate
    predictions = model.predict(X_test)

    print(f"\n===== {target_column} RESULTS =====")
    print("Accuracy:", round(accuracy_score(y_test, predictions), 4))
    print(classification_report(y_test, predictions, zero_division=0))

    # Save model
    model_path = MODEL_DIR / model_name
    joblib.dump(model, model_path)

    print("Model saved:", model_path)


def predict_ticket(ticket_text):

    # Load trained models
    type_model_path = MODEL_DIR / "ticket_type_model.pkl"
    priority_model_path = MODEL_DIR / "ticket_priority_model.pkl"

    type_model = joblib.load(type_model_path)
    priority_model = joblib.load(priority_model_path)

    # Predict ticket type and priority
    ticket_type = type_model.predict([ticket_text])[0]
    priority = priority_model.predict([ticket_text])[0]

    # Calculate prediction confidence
    type_confidence = max(type_model.predict_proba([ticket_text])[0])
    priority_confidence = max(priority_model.predict_proba([ticket_text])[0])

    return {
        "ticket_type": ticket_type,
        "priority": priority,
        "type_confidence": round(float(type_confidence), 4),
        "priority_confidence": round(float(priority_confidence), 4)
    }

if __name__ == "__main__":

    train_model("Ticket Type", "ticket_type_model.pkl")

    train_model("Ticket Priority", "ticket_priority_model.pkl")