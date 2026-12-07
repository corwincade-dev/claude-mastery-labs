"""Lab 6 - Your first Claude API call (Python).

Run:
    pip install anthropic
    export ANTHROPIC_API_KEY="sk-ant-..."
    (Windows PowerShell: $env:ANTHROPIC_API_KEY="sk-ant-...")
    python hello_claude.py
"""
from anthropic import Anthropic

client = Anthropic()  # reads ANTHROPIC_API_KEY from your environment

message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=500,
    system="You help small-business owners. Keep answers short.",
    messages=[
        {
            "role": "user",
            "content": "Give me three ideas to get more repeat "
            "customers for a coffee shop.",
        }
    ],
)

print(message.content[0].text)
usage = message.usage
print(f"\n[Tokens - in: {usage.input_tokens}, out: {usage.output_tokens}]")
