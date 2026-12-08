import subprocess
import sys
import pandas as pd
from flask import Flask, request
from loan_predictor import model, accuracy

app = Flask(__name__)

PAGE = """
<html>
<head>
<title>Loan Approval Predictor</title>
<style>
  body { margin: 0; background: #F4F2EC; color: #14213D; font-family: -apple-system, "Segoe UI", Arial, sans-serif; }
  header { background: #14213D; color: #F7F5EF; padding: 36px 20px; text-align: center; }
  header h1 { margin: 0 0 8px; font-size: 32px; }
  header p { margin: 0; color: #C9D1E0; }
  main { max-width: 760px; margin: 28px auto; padding: 0 20px; }
  .card { background: #FFFFFF; border-radius: 12px; padding: 24px; margin-bottom: 24px; box-shadow: 0 2px 8px rgba(20, 33, 61, 0.08); }
  .card h2 { margin-top: 0; font-size: 22px; }
  .card p { color: #4A5568; }
  button { background: #E8B931; color: #14213D; border: none; border-radius: 8px; padding: 12px 22px; font-size: 16px; font-weight: bold; cursor: pointer; }
  button:hover { background: #D4A520; }
  button:disabled { background: #DDD; color: #888; cursor: wait; }
  pre { background: #14213D; color: #E6ECF5; padding: 16px; border-radius: 8px; white-space: pre-wrap; font-size: 14px; line-height: 1.5; }
  pre:empty { display: none; }
  .fields { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 20px; }
  label { display: flex; flex-direction: column; font-weight: bold; font-size: 14px; gap: 6px; }
  input, select { padding: 10px; border: 1px solid #C9D1E0; border-radius: 6px; font-size: 16px; background: #FFFFFF; }
  .result { margin-top: 20px; padding: 16px; border-radius: 8px; font-size: 20px; font-weight: bold; text-align: center; }
  .result:empty { display: none; }
  .approved { background: #DFF3E4; color: #1B6B35; }
  .rejected { background: #FBE3E0; color: #9B2C1F; }
  .status { display: inline-block; background: #FFF4CC; padding: 6px 12px; border-radius: 20px; font-size: 14px; }
  footer { text-align: center; color: #6B7A99; font-size: 13px; padding-bottom: 28px; }
</style>
</head>
<body>
<header>
  <h1>Loan Approval Predictor</h1>
  <p>Predicting loan approval with a decision tree (test accuracy: ACCURACY)</p>
</header>

<main>
<div class="card">
  <h2>Run the code</h2>
  <p>Runs loan_predictor.py and shows the accuracy, the decision tree and the decision rules.</p>
  <form action="/run"><button>Run loan_predictor.py</button></form>
  <pre>OUTPUT</pre>
</div>

<div class="card">
  <h2>Check an application</h2>
  <form action="/predict">
    <div class="fields">
      <label>Monthly income <input name="income" type="number" value="5000"></label>
      <label>Loan amount (thousands) <input name="loan" type="number" value="130"></label>
      <label>Credit history
        <select name="credit"><option value="1">Good</option><option value="0">Bad</option></select>
      </label>
      <label>Married
        <select name="married"><option value="1">Yes</option><option value="0">No</option></select>
      </label>
      <label>Graduate
        <select name="graduate"><option value="1">Yes</option><option value="0">No</option></select>
      </label>
    </div>
    <button>Predict</button>
  </form>
  <div class="result RESULT_CLASS">RESULT</div>
</div>
</main>

<script>
  // keep the values that were entered in the form after the page reloads
  new URLSearchParams(location.search).forEach(function (value, name) {
    document.querySelector("[name=" + name + "]").value = value;
  });
</script>

<footer>Dataset: Loan Prediction dataset (Kaggle) · Model: scikit-learn DecisionTreeClassifier</footer>
</body>
</html>
"""


def show(output="", result="", result_class=""):
    # fill in the placeholders in the page
    page = PAGE.replace("ACCURACY", str(int(accuracy * 100)) + "%")
    page = page.replace("OUTPUT", output)
    page = page.replace("RESULT_CLASS", result_class)
    page = page.replace("RESULT", result)
    return page


@app.route("/")
def home():
    return show()


@app.route("/run")
def run():
    result = subprocess.run([sys.executable, "loan_predictor.py"], capture_output=True, text=True)
    return show(output=result.stdout + result.stderr)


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
        return show(result="Prediction: Approved", result_class="approved")
    else:
        return show(result="Prediction: Not approved", result_class="rejected")


if __name__ == "__main__":
    app.run(port=8000)
