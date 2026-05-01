import os
from anthropic import Anthropic

client = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))

def analyze_failures(failures):
    failure_text = "\n".join(
        [f"Predicted: {f['prediction']}, Actual: {f['label']}" for f in failures]
    )

    prompt = f"""
    Analyze these model failures and describe:
    - common patterns
    - what the model struggles with
    - possible improvements

    Failures:
    {failure_text}
    """

    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text