from app.ai_pipeline import run_pipeline

result = run_pipeline(
    "I have chest pain and sweating",
    65,
    True,
    True,
    False
)

print(result)
