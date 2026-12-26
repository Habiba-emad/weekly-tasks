"""
Chat Completion API with automated token and cost analysis.

Provider: Groq (OpenAI-compatible endpoint).
only base_url and model name changes.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

# ----------------------------------------------------------------------
# 1) Read the API key from the .env file (never write it inside the code)
# ----------------------------------------------------------------------
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise SystemExit("GROQ_API_KEY not found. Check that .env exists and holds the key.")

# ----------------------------------------------------------------------
# 2) Build the client, pointed at Groq instead of OpenAI
# ----------------------------------------------------------------------
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key,
)

MODEL = "openai/gpt-oss-20b"

# List prices in USD per 1,000,000 tokens.
# Taken from the provider's pricing page; update them if they change.
PRICES = {
    "openai/gpt-oss-20b": {"input": 0.075, "output": 0.30},
}

PROMPTS = [
    "Explain what an API is in two sentences.",
    # "Write a Python function that reverses a string.",
    # "What is a token in a language model?",
]


# ----------------------------------------------------------------------
# 3) One API call: send the prompt, read the answer, read the usage,
#    compute what it would cost at list price.
# ----------------------------------------------------------------------
def ask(prompt: str):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant. Answer in 3 sentences max."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7,
        max_tokens=200,
    )

    answer = response.choices[0].message.content
    usage = response.usage
    all_the_response =response
    price = PRICES.get(MODEL)
    if price is None:
        raise SystemExit(f"No price listed for model {MODEL}. Add it to PRICES.")

    cost = (
        usage.prompt_tokens / 1_000_000 * price["input"]
        + usage.completion_tokens / 1_000_000 * price["output"]
    )
    return answer, usage, cost, all_the_response


# ----------------------------------------------------------------------
# 4) Run every prompt, print the details, then a summary
# ----------------------------------------------------------------------
def main():
    total_tokens = 0
    total_cost = 0.0
    responses = []
    for i, prompt in enumerate(PROMPTS, start=1):
        answer, usage, cost, all_the_response = ask(prompt)
        total_tokens += usage.total_tokens
        total_cost += cost
        responses.append(answer)    # add the answer to the list
        print(f"\n=== Prompt {i} ===")
        print(f"Q: {prompt}")
        print(f"A: {answer.strip()}")
        print(
            f"tokens: input={usage.prompt_tokens} "
            f"output={usage.completion_tokens} "
            f"total={usage.total_tokens}"
        )
        print(f"cost:   ${cost:.8f}")

    print("\n--- Summary ---")
    print(f"prompts: {len(PROMPTS)}")
    print(f"tokens:  {total_tokens}")
    print(f"cost:    ${total_cost:.8f}  (list price; the free tier is billed at $0)")
    print(f"average cost per prompt: ${total_cost / len(PROMPTS):.8f}")
    print(f"all the returned responses: {all_the_response}")


if __name__ == "__main__":
    main()
