# First Iris Classification Model

A beginner machine-learning exercise that trains a **Random Forest classifier** with the Iris flower dataset and checks its predictions against a separate test CSV file.

## What it does

1. Reads the training and test data from `test_data/`.
2. Uses sepal length, sepal width, petal length, and petal width as input features.
3. Trains a `RandomForestClassifier` to predict the flower species.
4. Compares predictions with the actual species in the test file.
5. Prints the number of correct predictions and the test accuracy.

## Project files

```text
First Model/
├── iris.py
├── sk_learn.py
├── README.md
└── test_data/
    ├── train.csv
    └── test.csv
```

## Run it

Use Python 3.10 or newer. From this folder, install the two required packages:

```bash
python -m pip install pandas scikit-learn
python iris.py
```

The script also resolves the CSV files relative to its own location, so it can be launched from another working directory.

## Concepts practiced

- Loading CSV data with Pandas
- Separating input features (`X`) from target labels (`y`)
- Training a supervised classification model
- Making predictions on unseen test rows
- Comparing predictions with actual labels
- Calculating classification accuracy

## Learning-project limitations

- This is a small practice exercise, not a production model.
- The script reports accuracy on the supplied test file; it does not include cross-validation, hyperparameter tuning, or a full model evaluation report.
- The data files are part of this learning exercise. Results should not be treated as evidence of performance on every Iris dataset.
