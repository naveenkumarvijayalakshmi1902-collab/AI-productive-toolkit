from ai_client import generate_response

if __name__ == "__main__":
    code = input("Paste code to debug (single-line input): ")
    prompt = f"Find bugs in this code. Explain the cause and provide corrected code:\n{code}"
    print(generate_response(prompt, "You are a careful Python debugging assistant."))
