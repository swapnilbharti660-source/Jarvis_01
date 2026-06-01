
from openai import OpenAI

client = OpenAI(
  api_key="YOUR_OPENAI_API_KEY"
)

response = client.responses.create(
  model="gpt-5-nano",
  input="what is coading",
  store=True,
)

print(response.output_text)
