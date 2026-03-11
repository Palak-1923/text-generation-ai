from transformers import pipeline

# Load text generation model
generator = pipeline("text-generation", model="gpt2")

def generate_text(prompt):

    result = generator(
        prompt,
        max_length=100,
        num_return_sequences=1
    )

    return result[0]['generated_text']


def main():

    print("AI Text Generator")
    print("-----------------")

    prompt = input("Enter your prompt: ")

    output = generate_text(prompt)

    print("\nGenerated Text:\n")
    print(output)


if __name__ == "__main__":
    main()
