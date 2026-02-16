from fastapi import FastAPI
from pydantic import BaseModel

from backend.service import get_user, get_order

app = FastAPI()

class ToolRequest(BaseModel):
    tool_name: str
    arguments: dict
    
@app.get("/")
def root():
    return {"status": "MCP server running"}

@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/call_tool")
def call_tool(request: ToolRequest):

    if request.tool_name == "get_user":
        return {"result": get_user(request.arguments["user_id"])}

    elif request.tool_name == "get_order":
        return {"result": get_order(request.arguments["order_id"])}

    return {"error": "Unknown tool"}
