"""Spam detection model train karta hai.

Usage:
    python train.py                          # data/emails.csv use karega
    python train.py --data data/spam.csv     # Kaggle dataset (v1,v2 columns) bhi chalega
"""
import argparse

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


def load_data(path):
    try:
        df = pd.read_csv(path)
    except UnicodeDecodeError:
        df = pd.read_csv(path, encoding="latin-1")

    cols = {c.lower(): c for c in df.columns}
    # Alag-alag Kaggle datasets ke column names handle karta hai
    if "label" in cols and "text" in cols:
        df = df[[cols["label"], cols["text"]]]
    elif "v1" in cols and "v2" in cols:
        df = df[[cols["v1"], cols["v2"]]]
    elif "category" in cols and "message" in cols:
        df = df[[cols["category"], cols["message"]]]
    elif "label" in cols and "text" not in cols and "email" in cols:
        df = df[[cols["label"], cols["email"]]]
    else:
        raise ValueError(f"Columns samajh nahi aaye: {list(df.columns)}. 'label' aur 'text' columns chahiye.")

    df.columns = ["label", "text"]
    df = df.dropna()
    df["label"] = df["label"].astype(str).str.strip().str.lower()
    df["label"] = df["label"].map({"spam": 1, "ham": 0, "1": 1, "0": 0})
    df = df.dropna(subset=["label"])
    df["label"] = df["label"].astype(int)
    return df


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/emails.csv")
    parser.add_argument("--out", default="model/spam_model.joblib")
    args = parser.parse_args()

    df = load_data(args.data)
    print(f"Dataset: {len(df)} emails | spam: {df['label'].sum()} | ham: {(df['label'] == 0).sum()}")

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["label"], test_size=0.2, random_state=42, stratify=df["label"]
    )

    candidates = {
        "Naive Bayes": MultinomialNB(),
        "Logistic Regression": LogisticRegression(max_iter=1000),
    }

    best_name, best_model, best_acc = None, None, -1
    for name, clf in candidates.items():
        pipe = Pipeline([
            ("tfidf", TfidfVectorizer(stop_words="english", lowercase=True, ngram_range=(1, 2))),
            ("clf", clf),
        ])
        pipe.fit(X_train, y_train)
        acc = accuracy_score(y_test, pipe.predict(X_test))
        print(f"{name:<22} accuracy: {acc:.4f}")
        if acc > best_acc:
            best_name, best_model, best_acc = name, pipe, acc

    print(f"\nBest model: {best_name} (accuracy {best_acc:.4f})\n")
    pred = best_model.predict(X_test)
    print("Classification report:")
    print(classification_report(y_test, pred, target_names=["ham", "spam"]))
    print("Confusion matrix [[TN FP] [FN TP]]:")
    print(confusion_matrix(y_test, pred))

    joblib.dump(best_model, args.out)
    print(f"\nModel save ho gaya: {args.out}")


if __name__ == "__main__":
    main()
