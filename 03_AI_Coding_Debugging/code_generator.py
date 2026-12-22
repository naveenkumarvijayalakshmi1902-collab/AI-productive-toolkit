from ai_client import generate_response

if __name__ == "__main__":
    task = input("Describe the program you need: ")
    print(generate_response(
        f"Write Python code for this task: {task}. Include comments and a short usage example.",
        "You are an experienced Python developer."
    ))
