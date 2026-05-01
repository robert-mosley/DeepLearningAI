from openai import OpenAI

client = OpenAI()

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

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content