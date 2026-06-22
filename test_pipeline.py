from app.symptom_extractor import extract_symptoms
from app.ml_department import predict_department
from app.ml_disease import predict_disease

text = """
I have chest pain and sweating.
"""

print(extract_symptoms(text))
print(predict_department(text))
print(predict_disease(text))
