from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

completion = client.chat.completions.create(
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    messages=[
        {"role": "user", "content": "Explain the importance of fast language models"}
    ]
)

print(completion.choices[0].message.content)
