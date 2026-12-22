from ai_client import generate_response

def run(request):
    return generate_response(
        request,
        "You are a coding assistant. Explain assumptions, provide readable code, and mention limitations."
    )
