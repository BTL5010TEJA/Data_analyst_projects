
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# Load data
df = pd.read_csv('../data/raw/customer_churn_data.csv')

# Features and target
X = df.drop('Churn', axis=1)
y = df['Churn']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Model
model = RandomForestClassifier(
    n_estimators=150,
    random_state=42,
    max_depth=8
)

# Train
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluation
print("Accuracy:", round(accuracy_score(y_test, y_pred), 3))
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# Save predictions
output = X_test.copy()
output['Actual_Churn'] = y_test.values
output['Predicted_Churn'] = y_pred
output.to_csv('../data/processed/churn_predictions.csv', index=False)

print("Predictions saved successfully.")
