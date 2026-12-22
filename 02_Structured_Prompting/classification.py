from ai_client import generate_response

def classify(text: str) -> str:
    prompt = f"Classify the text as Positive, Negative, or Neutral. Return only the label.\nText: {text}"
    return generate_response(prompt)

if __name__ == "__main__":
    print(classify(input("Enter text: ")))
