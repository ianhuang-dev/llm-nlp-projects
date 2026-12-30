#do pip install torch transformers
from transformers import pipeline

pipe = pipeline("text-generation", model="openai-community/gpt2")

while True:
    prompt = input("You: ")
    if prompt == "quit":
        break

    result = pipe(prompt, max_new_tokens=40, do_sample=True)

    print(result[0]["generated_text"])