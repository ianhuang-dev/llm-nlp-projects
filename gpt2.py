from transformers import pipeline
import textfilter

generator = pipeline('text-generation', model='gpt2')

response = generator("have a great summer", max_length=30, num_return_sequences=5)
 
text = textfilter.make_text(response)

print(text)

