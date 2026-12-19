from openai import OpenAI

client = OpenAI(
    api_key="abcde",
    base_url="http://localhost:8000/v1"
)

response = client.chat.completions.create(
    model="gemini-3.1-flash-lite",
    messages=[
        {"role": "user", "content": "你好"}
    ]
)

print(response.choices[0].message.content)