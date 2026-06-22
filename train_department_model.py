import pandas as pd
import pickle

from sklearn.pipeline import Pipeline

from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.linear_model import (
    LogisticRegression
)

df = pd.read_csv(
    "datasets/department_dataset.csv"
)

X = df["text"]

y = df["department"]

model = Pipeline([

    (
        "tfidf",
        TfidfVectorizer()
    ),

    (
        "classifier",
        LogisticRegression()
    )

])

model.fit(
    X,
    y
)

pickle.dump(
    model,
    open(
        "department_model.pkl",
        "wb"
    )
)

print("Model Trained")
