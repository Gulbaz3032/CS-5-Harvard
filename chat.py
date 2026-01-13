from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    input = "in one sentence what is cs 50",
    model = "gpt-5"
)

print(response.output_text)