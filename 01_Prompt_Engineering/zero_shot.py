from ai_client import generate_response

prompt = """Classify this review as Positive, Negative, or Neutral.
Review: The delivery was quick and the product works perfectly.
Return only the label."""

if __name__ == "__main__":
    print(generate_response(prompt))
