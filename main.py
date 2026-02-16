import requests
import ollama

MCP_URL = "http://localhost:8000/call_tool"

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_user",
            "description": "Fetch user details by user_id",
            "parameters": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "integer"}
                },
                "required": ["user_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_order",
            "description": "Fetch order details by order_id",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "integer"}
                },
                "required": ["order_id"]
            }
        }
    }
]

def chat(user_input):
    messages = [{"role": "user", "content": user_input}]

    response = ollama.chat(
        model="llama3",
        messages=messages,
        tools=tools
    )

    if response["message"].get("tool_calls"):

        tool_call = response["message"]["tool_calls"][0]
        tool_name = tool_call["function"]["name"]
        arguments = tool_call["function"]["arguments"]

        tool_response = requests.post(
            MCP_URL,
            json={
                "tool_name": tool_name,
                "arguments": arguments
            }
        ).json()

        messages.append(response["message"])

        messages.append({
            "role": "tool",
            "content": str(tool_response["result"])
        })

        final = ollama.chat(
            model="llama3",
            messages=messages
        )

        return final["message"]["content"]

    return response["message"]["content"]


if __name__ == "__main__":
    while True:
        q = input("Ask: ")
        print(chat(q))
