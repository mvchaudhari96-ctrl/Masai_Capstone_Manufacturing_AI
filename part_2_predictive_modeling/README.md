# Part 2 – Predictive Modeling

## Project Overview

This phase focuses on building machine learning models to predict manufacturing batch status using production process parameters collected from the Dry Blend Material Handling System, Automixer Automation, SCADA Operation, and PVC/UPVC Compounding process.

## Objectives

- Load the cleaned dataset
- Select features and target variable
- Split the dataset into training and testing sets
- Preprocess numerical and categorical data
- Train multiple machine learning models
- Compare model performance
- Perform hyperparameter tuning
- Save the best model

## Dataset

- Source: Cleaned Manufacturing Dataset
- Rows: 1000
- Columns: 22

## Models Used

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

## Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1 Score
- Cross Validation Score

## Hyperparameter Tuning

GridSearchCV was used to optimize the Random Forest model.

## Output Files

- part2.ipynb
- model.pkl
- README.md
- requirements.txt

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Matplotlib