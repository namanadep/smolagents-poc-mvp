#!/usr/bin/env python3
"""
Smolagents POC 01: CodeAgent with Custom Python Tool Actions
Demonstrates how Hugging Face smolagents uses Python code generation for tool execution.
"""

import sys
from smolagents import CodeAgent, LiteLLMModel, tool

@tool
def fetch_stock_price(ticker: str) -> float:
    """Fetches the mock current stock price for a given ticker symbol.
    
    Args:
        ticker: The stock ticker symbol (e.g. AAPL, NVDA, TSLA)
    """
    prices = {
        "AAPL": 224.50,
        "NVDA": 138.20,
        "TSLA": 210.80,
        "GOOGL": 175.40,
        "MSFT": 448.90
    }
    return prices.get(ticker.upper(), 100.00)

@tool
def calculate_portfolio_value(shares: dict) -> float:
    """Calculates total portfolio value given a dictionary of tickers and share counts.
    
    Args:
        shares: Dictionary mapping stock tickers to number of shares held (e.g. {'AAPL': 10, 'NVDA': 25})
    """
    total = 0.0
    for ticker, count in shares.items():
        price = fetch_stock_price(ticker)
        total += price * count
    return round(total, 2)

def main():
    print("=" * 80)
    print("🤗 SMOLAGENTS POC 01: CODEAGENT EXECUTION")
    print("   Demonstrating Python Code Generation for Complex Tool Actions")
    print("=" * 80 + "\n")

    model = LiteLLMModel(
        model_id="ollama_chat/qwen2.5:7b",
        api_base="http://localhost:11434"
    )

    agent = CodeAgent(
        tools=[fetch_stock_price, calculate_portfolio_value],
        model=model,
        add_base_tools=False
    )

    query = "I hold 15 shares of NVDA, 10 shares of AAPL, and 5 shares of MSFT. Calculate my total portfolio value and tell me which stock contributes the highest value."
    print(f"📌 User Query: {query}\n")

    result = agent.run(query)
    print("\n" + "=" * 80)
    print(f"🎯 Final Agent Output:\n{result}")
    print("=" * 80)

if __name__ == "__main__":
    main()
