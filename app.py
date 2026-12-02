"""Simple web interface. Run: python app.py  ->  http://127.0.0.1:5000"""
import joblib
from flask import Flask, render_template, request

app = Flask(__name__)
model = joblib.load("model/spam_model.joblib")


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    text = ""
    if request.method == "POST":
        text = request.form.get("email", "").strip()
        if text:
            pred = model.predict([text])[0]
            prob = model.predict_proba([text])[0][1]
            result = {"label": "SPAM" if pred == 1 else "NOT SPAM", "spam": pred == 1, "prob": f"{prob:.1%}"}
    return render_template("index.html", result=result, text=text)


if __name__ == "__main__":
    app.run(debug=False)
