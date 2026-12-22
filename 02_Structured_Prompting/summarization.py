from ai_client import generate_response

def summarize(text: str) -> str:
    return generate_response(
        f"Summarize the following text in 5 concise bullet points:\n\n{text}",
        "You are a precise summarization assistant."
    )

if __name__ == "__main__":
    print(summarize(input("Paste text to summarize: ")))
