from ai_client import generate_response

def run(topic):
    return generate_response(
        f"Create a research starting brief about {topic}. Separate established background, questions to investigate, and suggested search terms. Do not invent citations."
    )
