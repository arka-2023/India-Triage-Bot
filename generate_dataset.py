import pandas as pd

data = []

cardiology = [
    "chest pain",
    "heart pain",
    "pain in chest",
    "tightness in chest",
    "cardiac discomfort"
]

for item in cardiology:
    data.append([
        item,
        "Cardiology"
    ])

general = [
    "fever",
    "high fever",
    "body ache",
    "viral fever"
]

for item in general:
    data.append([
        item,
        "General Medicine"
    ])

df = pd.DataFrame(
    data,
    columns=[
        "text",
        "department"
    ]
)

df.to_csv(
    "datasets/department_dataset.csv",
    index=False
)

print("Dataset Created")
