from embedding import embed_text

vector = embed_text(
    "Employee onboarding form"
)

print(len(vector))