# Loan Approval Predictor

Predicts if a loan application is approved using a decision tree (scikit-learn).
Features used: income, loan amount, credit history, married, graduate.

Dataset: Loan Prediction dataset (Kaggle / Analytics Vidhya), in `data/loan_data.csv`.

## Run without installing anything

Open `loan_predictor.html` in any browser (double-click it). It runs the same Python code
inside the browser using Pyodide, with the dataset built into the file.
It needs internet the first time it loads.

## Setup

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the script

```
python loan_predictor.py
```

Prints the accuracy, the decision tree and the decision rules.

## Run the website

```
python app.py
```

Then open http://127.0.0.1:8000 in a browser.

In VS Code: open `loan_predictor.py` or `app.py` and press the Run button (top right).
