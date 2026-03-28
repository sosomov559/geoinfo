import os
from transformers import pipeline

print("Loading model...")

pipe = pipeline(
    "text-generation",
    model="gpt2"
)

print("Model loaded! ✅")
print("Type 'exit' to quit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    print("AI: ", end="", flush=True)

    result = pipe(
        user_input,
        max_new_tokens=100,
        do_sample=True,
        temperature=0.7
    )

    print(result[0]["generated_text"])