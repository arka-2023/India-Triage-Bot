from app.ai_pipeline import run_pipeline

result = run_pipeline(
    "I have chest pain and sweating",
    58,
    True,
    False,
    False
)

print(result)
