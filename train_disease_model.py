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
    "datasets/disease_dataset.csv"
)

X = df["symptoms"]
y = df["disease"]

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

model.fit(X,y)

pickle.dump(
    model,
    open(
        "models/disease_model.pkl",
        "wb"
    )
)

print("Disease model trained")
