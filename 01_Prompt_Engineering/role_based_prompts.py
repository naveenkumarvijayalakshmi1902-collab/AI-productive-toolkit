from ai_client import generate_response

if __name__ == "__main__":
    prompt = "Explain Python lists to a beginner using one short example."
    print(generate_response(prompt, system_role="You are a patient Python instructor."))
