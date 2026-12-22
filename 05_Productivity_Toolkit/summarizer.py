from ai_client import generate_response

def run(text):
    return generate_response(f"Summarize this text with key points and action items:\n{text}")
