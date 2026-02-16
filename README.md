# MCP + Ollama AI System

This project demonstrates:

- FastAPI MCP server
- Backend service layer
- Ollama LLM with tool calling
- Streamlit UI

## Architecture

User → UI → Ollama → MCP Server → Backend → Response

## Run MCP Server

uvicorn app_server:app --reload

## Run UI

streamlit run ui.py

## Requirements

- Python 3.10+
- Ollama installed
- Model: qwen2.5
