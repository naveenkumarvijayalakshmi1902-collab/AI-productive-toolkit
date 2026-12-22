import json
from ai_client import generate_response

prompt = """Extract the person's name, age and field from this text:
"John is 22 years old and studies Artificial Intelligence."
Return valid JSON only with keys name, age, field."""

if __name__ == "__main__":
    raw = generate_response(prompt)
    try:
        data = json.loads(raw)
        print(json.dumps(data, indent=2))
    except json.JSONDecodeError:
        print("The model did not return valid JSON:")
        print(raw)
