import subprocess
import sys
import pandas as pd
from flask import Flask, request
from loan_predictor import model

app = Flask(__name__)

PAGE = """
<html>
<head><title>Loan Approval Predictor</title></head>
<body style="font-family: Arial; max-width: 700px; margin: 40px auto;">
<h1>Loan Approval Predictor</h1>

<h2>Run the code</h2>
<form action="/run"><button>Run loan_predictor.py</button></form>
<pre>{output}</pre>

<h2>Check an application</h2>
<form action="/predict">
  Income: <input name="income" value="5000"><br><br>
  Loan amount: <input name="loan" value="130"><br><br>
  Credit history:
  <select name="credit"><option value="1">Good</option><option value="0">Bad</option></select><br><br>
  Married:
  <select name="married"><option value="1">Yes</option><option value="0">No</option></select><br><br>
  Graduate:
  <select name="graduate"><option value="1">Yes</option><option value="0">No</option></select><br><br>
  <button>Predict</button>
</form>
<h3>{result}</h3>
</body>
</html>
"""


@app.route("/")
def home():
    return PAGE.format(output="", result="")


@app.route("/run")
def run():
    result = subprocess.run([sys.executable, "loan_predictor.py"], capture_output=True, text=True)
    return PAGE.format(output=result.stdout + result.stderr, result="")


@app.route("/predict")
def predict():
    applicant = pd.DataFrame([{
        "Income": float(request.args["income"]),
        "LoanAmount": float(request.args["loan"]),
        "CreditHistory": int(request.args["credit"]),
        "Married": int(request.args["married"]),
        "Graduate": int(request.args["graduate"]),
    }])
    if model.predict(applicant)[0] == 1:
        result = "Prediction: Approved"
    else:
        result = "Prediction: Not approved"
    return PAGE.format(output="", result=result)


if __name__ == "__main__":
    app.run(port=8000)
