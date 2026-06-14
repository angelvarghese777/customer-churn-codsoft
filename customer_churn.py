import pandas as pd

# load the data
df = pd.read_csv("customer_churn_data.csv")

# since details like rownumber and customer id are not really useful for prediction we can drop them
df = df.drop(["RowNumber", "CustomerId", "Surname"], axis=1)

# label encoding process
from sklearn.preprocessing import LabelEncoder

gender_encoder = LabelEncoder()
geography_encoder = LabelEncoder()

df["Gender"] = gender_encoder.fit_transform(df["Gender"])
df["Geography"] = geography_encoder.fit_transform(df["Geography"])

# defining x and y, features and the target. in this case whether customer stayed or exited.
X = df.drop("Exited", axis=1)
y = df["Exited"]

# split the data into train and test sets.
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# implementing logistic regression. using standardscaler because bigger values might affect performance of logistic regression.


from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# scaling
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

log_model = LogisticRegression(max_iter=1000)

log_model.fit(X_train_scaled, y_train)

log_predictions = log_model.predict(X_test_scaled)

log_accuracy = accuracy_score(y_test, log_predictions)

# implementing random forest to compare. because random forest performs better on new complex data than logistic regression.

from sklearn.ensemble import RandomForestClassifier

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

rf_accuracy = accuracy_score(y_test, rf_predictions)

# comparing both the model results. printing the one with better accuracy. for this case after testing i found it is random forest.

print("Customer Churn Prediction Results")
print("-" * 35)

print(f"Logistic Regression Accuracy: {log_accuracy:.4f}")
print(f"Random Forest Accuracy: {rf_accuracy:.4f}")

if rf_accuracy > log_accuracy:
    print("\nFinal Model Chosen: Random Forest")
    print("Random Forest performed better on this dataset.")
else:
    print("\nFinal Model Chosen: Logistic Regression")
    print("Logistic Regression performed better on this dataset.")