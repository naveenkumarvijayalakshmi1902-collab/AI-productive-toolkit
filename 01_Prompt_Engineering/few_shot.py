from ai_client import generate_response

prompt = """Classify each review as Positive, Negative, or Neutral.
Review: Excellent quality. -> Positive
Review: It broke after one day. -> Negative
Review: It is an average product. -> Neutral

Review: The delivery was quick and the product works perfectly.
Label:"""

if __name__ == "__main__":
    print(generate_response(prompt))
