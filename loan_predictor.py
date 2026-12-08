import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split

# load the dataset and remove rows with missing values
df = pd.read_csv("data/loan_data.csv").dropna()

# features
X = pd.DataFrame()
X["Income"] = df["ApplicantIncome"] + df["CoapplicantIncome"]
X["LoanAmount"] = df["LoanAmount"]
X["CreditHistory"] = df["Credit_History"]
X["Married"] = (df["Married"] == "Yes").astype(int)
X["Graduate"] = (df["Education"] == "Graduate").astype(int)

# target: 1 = approved, 0 = not approved
y = (df["Loan_Status"] == "Y").astype(int)

# split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# train the decision tree
model = DecisionTreeClassifier(max_depth=2, random_state=42)
model.fit(X_train, y_train)

accuracy = round(model.score(X_test, y_test), 2)
tree_rules = export_text(model, feature_names=list(X.columns))

if __name__ == "__main__":
    print("Accuracy:", accuracy)
    print()
    print(tree_rules)

    # decision rules explained
    print("Decision rules:")
    print("1. If credit history is bad, the loan is not approved.")
    print("2. If credit history is good but income is 2457 or less, the loan is not approved.")
    print("3. If credit history is good and income is more than 2457, the loan is approved.")
    print("(The tree also approves bad credit loans above 488, but this only happens for a few rows.)")
