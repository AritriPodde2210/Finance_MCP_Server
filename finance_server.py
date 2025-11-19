# finance_server.py

import os
import sys
import logging
import requests
import yfinance as yf
from dotenv import load_dotenv
from fastmcp import FastMCP

logging.basicConfig(
    level=logging.DEBUG,
    format="[DEBUG] %(message)s",
    stream=sys.stderr
)

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

mcp = FastMCP("finance-mcp")


# Groq LLM
def groq_chat(prompt: str):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": "You are a finance assistant."},
            {"role": "user", "content": prompt},
        ],
    }

    response = requests.post(url, headers=headers, json=data).json()

    try:
        return response["choices"][0]["message"]["content"]
    except Exception:
        return "Error: Groq LLM did not return text."
    

#  Tools 

@mcp.tool()
def fetch_news(ticker: str):
    logging.debug(f"fetch_news called with {ticker}")
    result = groq_chat(f"Give me the latest financial news for {ticker}.")
    return {"ticker": ticker, "news": result}


@mcp.tool()
def fetch_price(ticker: str):
    logging.debug(f"fetch_price called with {ticker}")

    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period="1d")

        if data.empty:
            return {"error": f"Invalid ticker or no price data for '{ticker}'"}

        price = float(data["Close"].iloc[-1])

        return {"ticker": ticker, "price": price}

    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
def fetch_company_info(ticker: str):
    logging.debug(f"fetch_company_info called with {ticker}")
    result = groq_chat(f"Provide detailed company info about {ticker}.")
    return {"ticker": ticker, "company_info": result}



if __name__ == "__main__":
    logging.debug("Finance MCP Server Started")
    mcp.run(transport="stdio")
