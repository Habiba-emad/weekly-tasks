## week3 - Chat Completion API with token and cost analysis

A Python script that calls an OpenAI-compatible chat completions endpoint (Groq), prints the full response, reads the token usage, and computes the cost at list price.

### Setup

python -m venv .venv
.venv\\Scripts\\python -m pip install -r requirements.txt

### Run

Create a .env file in this folder containing:

GROQ_API_KEY=your_key_here

Then run:

.venv\\Scripts\\python cost_analysis.py