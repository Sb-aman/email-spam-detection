# Email Spam Detection (Machine Learning)

TF-IDF + Naive Bayes / Logistic Regression se email ko SPAM ya HAM classify karta hai.

## Setup & Run
```
pip install -r requirements.txt
python generate_sample_data.py     # sample dataset (optional, already included)
python train.py                    # model train + accuracy report
python predict.py "You won a free iPhone, click here"
python app.py                      # web UI: http://127.0.0.1:5000
```

## Real dataset use karna (recommended)
Included `data/emails.csv` sirf demo ke liye template-based hai, isliye accuracy 100% aati hai (real nahi).
Kaggle se "SMS Spam Collection" (`spam.csv`) ya "Spam Email Dataset" download karke `data/` me rakho:
```
python train.py --data data/spam.csv
```
