"""Lab 8 - Tool use: let Claude call your own Python function.

Claude never runs your code itself. It asks *you* to run a tool, you run it,
and you send back the result. This file shows that full loop.

Run:
    pip install anthropic
    python tool_use.py
"""
from anthropic import Anthropic

client = Anthropic()
MODEL = "claude-sonnet-5-5"

# 1. Your real function (here: a fake order database)
ORDERS = {
    "A1001": {"status": "shipped", "carrier": "UPS", "eta": "Dec 12"},
    "A1002": {"status": "processing", "carrier": None, "eta": "Dec 15"},
}


def get_order_status(order_id: str) -> str:
    order = ORDERS.get(order_id.upper())
    if order is None:
        return f"No order found with ID {order_id}."
    carrier = order["carrier"] or "not assigned yet"
    return (
        f"Order {order_id}: {order['status']}, "
        f"carrier {carrier}, ETA {order['eta']}."
    )


# 2. Describe the tool so Claude knows when and how to use it
TOOLS = [
    {
        "name": "get_order_status",
        "description": "Look up the current status of a customer order "
        "by its order ID (e.g. A1001).",
        "input_schema": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "The order ID, like A1001",
                }
            },
            "required": ["order_id"],
        },
    }
]


def ask(question: str) -> str:
    messages = [{"role": "user", "content": question}]
    while True:
        response = client.messages.create(
            model=MODEL, max_tokens=800, tools=TOOLS, messages=messages
        )
        if response.stop_reason != "tool_use":
            return "".join(
                b.text for b in response.content if b.type == "text"
            )

        # 3. Claude asked for a tool: run it and send back the result
        messages.append({"role": "assistant", "content": response.content})
        results = []
        for block in response.content:
            if block.type == "tool_use" and block.name == "get_order_status":
                print(f"  -> Claude called get_order_status({block.input})")
                results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": get_order_status(**block.input),
                })
        messages.append({"role": "user", "content": results})


if __name__ == "__main__":
    print(ask("Hi! Where is my order A1001, and when will it arrive?"))
