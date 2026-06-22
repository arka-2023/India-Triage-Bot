from app.ai_pipeline import run_pipeline

result = run_pipeline(
    "P001",
    "I have chest pain and sweating",
    70,
    True,
    True,
    False
)

print(result)
