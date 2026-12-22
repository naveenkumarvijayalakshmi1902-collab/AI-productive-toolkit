from ai_client import generate_response

if __name__ == "__main__":
    code = input("Paste code to explain (single-line input): ")
    print(generate_response(f"Explain this code step by step for a beginner:\n{code}"))
