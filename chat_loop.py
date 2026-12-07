"""Lab 6 (bonus) - A tiny chat program that remembers the conversation.

Type your message and press Enter. Type 'quit' to stop.
"""
from anthropic import Anthropic

client = Anthropic()
# Claude has no memory between API calls, so we resend the whole
# conversation every time.
history = []

while True:
    user_text = input("You: ").strip()
    if user_text.lower() in {"quit", "exit"}:
        break
    history.append({"role": "user", "content": user_text})

    reply = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=800,
        messages=history,
    )
    answer = reply.content[0].text
    history.append({"role": "assistant", "content": answer})
    print(f"Claude: {answer}\n")
