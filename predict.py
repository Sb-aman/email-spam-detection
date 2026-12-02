"""Trained model se email check karo.

Usage:
    python predict.py "Congratulations! You won a free iPhone, click here"
    python predict.py            # interactive mode
"""
import sys

import joblib

MODEL_PATH = "model/spam_model.joblib"


def classify(model, text):
    pred = model.predict([text])[0]
    prob = model.predict_proba([text])[0][1]
    return ("SPAM" if pred == 1 else "HAM (not spam)"), prob


def main():
    try:
        model = joblib.load(MODEL_PATH)
    except FileNotFoundError:
        sys.exit("Model nahi mila. Pehle chalao: python train.py")

    if len(sys.argv) > 1:
        label, prob = classify(model, " ".join(sys.argv[1:]))
        print(f"Result: {label} | spam probability: {prob:.2%}")
        return

    print("Email text likho (band karne ke liye 'exit'):")
    while True:
        text = input("\n> ").strip()
        if text.lower() in {"exit", "quit", "q"}:
            break
        if not text:
            continue
        label, prob = classify(model, text)
        print(f"Result: {label} | spam probability: {prob:.2%}")


if __name__ == "__main__":
    main()
