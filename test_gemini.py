from llm.gemini_client import model

response = model.generate_content(
    "What is 2+2?"
)


print(response.text)