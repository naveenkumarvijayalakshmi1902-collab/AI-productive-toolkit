from ai_client import generate_response

if __name__ == "__main__":
    topic = input("Enter a topic: ")
    prompt = f"Write a clear, engaging 150-word introduction about: {topic}"
    print(generate_response(prompt))
