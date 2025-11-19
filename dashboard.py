import streamlit as st
import asyncio
import json

from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport



#  Streamlit

def run_async(coro):
    try:
        loop = asyncio.get_running_loop()
        return loop.run_until_complete(coro)
    except RuntimeError:
        return asyncio.run(coro)


# ---------------------------
# MCP CLIENT CALL
# ---------------------------
async def call_mcp_tool(tool_name, params):
    transport = PythonStdioTransport(script_path="finance_server.py")
    client = Client(transport=transport)

    async with client:
        result = await client.call_tool(tool_name, params)
        return result.data


# ---------------------------
# STREAMLIT UI
# ---------------------------
st.set_page_config(page_title="AI Finance Dashboard", layout="wide")
st.title(" AI Finance Dashboard ")

query = st.text_input(
    "Enter company name, stock ticker, or financial topic:",
    placeholder=""
)

tool_choice = st.selectbox(
    "Select data type:",
    ["fetch_news", "fetch_price", "fetch_company_info"]
)

if st.button("Search"):
    if not query.strip():
        st.warning("Please enter something to search.")
    else:
        with st.spinner("Fetching data from MCP server..."):
            try:
                result = run_async(call_mcp_tool(tool_choice, {"ticker": query}))
                st.success("Results received!")
                st.json(result)

            except Exception as e:
                st.error(f"Error: {e}")
