import streamlit as st
import requests
import ollama

MCP_URL = "http://localhost:8000/call_tool"

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_user",
            "description": "Use this tool to fetch user details",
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
            "description": "Use this tool to fetch order details",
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

st.set_page_config(page_title="MCP AI System", layout="wide")
st.title("🤖 MCP + Ollama AI System")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
user_input = st.chat_input("Ask something about users or orders...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    # Call LLM
    response = ollama.chat(
        model="qwen2.5",
        messages=st.session_state.messages,
        tools=tools
    )

    message = response["message"]

    # If tool call required
    if message.get("tool_calls"):

        tool_call = message["tool_calls"][0]
        tool_name = tool_call["function"]["name"]
        arguments = tool_call["function"]["arguments"]

        # Call MCP
        tool_response = requests.post(
            MCP_URL,
            json={
                "tool_name": tool_name,
                "arguments": arguments
            }
        ).json()

        st.session_state.messages.append(message)

        st.session_state.messages.append({
            "role": "tool",
            "content": str(tool_response["result"])
        })

        # Final LLM response
        final = ollama.chat(
            model="qwen2.5",
            messages=st.session_state.messages
        )

        final_content = final["message"]["content"]

    else:
        final_content = message["content"]

    st.session_state.messages.append({"role": "assistant", "content": final_content})

    with st.chat_message("assistant"):
        st.write(final_content)
