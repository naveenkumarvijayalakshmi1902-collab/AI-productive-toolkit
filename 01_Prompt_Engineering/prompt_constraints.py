from ai_client import generate_response

prompt = """Explain machine learning.
Constraints:
- Use simple English.
- Use exactly 3 bullet points.
- Keep the entire answer under 60 words."""

if __name__ == "__main__":
    print(generate_response(prompt))
