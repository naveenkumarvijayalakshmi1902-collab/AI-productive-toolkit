from ai_client import generate_response

def run(resume_text):
    return generate_response(
        f"Improve the clarity and impact of this resume content. Do not invent qualifications or experience:\n{resume_text}",
        "You are an ethical resume writing assistant."
    )
