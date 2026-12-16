from pathlib import Path
import logging

import pandas as pd
from sklearn.ensemble import RandomForestClassifier

logging.basicConfig(level=logging.INFO, format="%(message)s")

# Resolve CSV paths relative to this script so it works from any folder.
data_dir = Path(__file__).resolve().parent / "test_data"
train_data = pd.read_csv(data_dir / "train.csv")
test_data = pd.read_csv(data_dir / "test.csv")

# Use all columns except the final species column as model features.
X_train = train_data.iloc[:, :-1]
y_train = train_data.iloc[:, -1]
X_test = test_data.iloc[:, :-1]
y_test = test_data.iloc[:, -1]

# Train a reproducible Random Forest classifier.
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Predict species for the test records.
predictions = model.predict(X_test)
prediction_table = pd.DataFrame({"Predicted": predictions, "Actual": y_test})

correct = (prediction_table["Predicted"] == prediction_table["Actual"]).sum()
total = len(prediction_table)

for row in prediction_table[prediction_table["Predicted"] != prediction_table["Actual"]].itertuples():
    logging.info("Not matched - Predicted: %s, Actual: %s", row.Predicted, row.Actual)

logging.info("Total correct predictions: %s/%s", correct, total)
if total:
    logging.info("Accuracy: %.2f%%", correct * 100 / total)
else:
    logging.info("No test records were available to evaluate.")
