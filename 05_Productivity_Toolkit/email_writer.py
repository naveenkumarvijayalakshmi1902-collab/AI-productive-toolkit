from ai_client import generate_response

def run(request):
    return generate_response(
        f"Draft a professional email based on this request: {request}",
        "You are a professional business communication assistant."
    )
