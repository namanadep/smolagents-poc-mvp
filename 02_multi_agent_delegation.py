#!/usr/bin/env python3
"""
Smolagents POC 02: Multi-Agent Delegation with ManagedAgent
Demonstrates how a Manager CodeAgent orchestrates specialized worker agents.
"""

import sys
from smolagents import CodeAgent, ManagedAgent, LiteLLMModel, tool

@tool
def search_financial_news(company: str) -> str:
    """Searches recent market news and quarterly earnings highlights for a company.
    
    Args:
        company: The name or ticker of the company
    """
    news_db = {
        "NVDA": "NVIDIA reported Q3 revenue of $35.1B, up 94% YoY driven by Hopper & Blackwell AI chip demand.",
        "AAPL": "Apple released iPhone 16 lineup with Apple Intelligence features, Q4 revenue reached $94.9B.",
        "TSLA": "Tesla reported Q3 automotive gross margins of 17.1% and expanded Full Self-Driving rollout."
    }
    return news_db.get(company.upper(), f"No recent news found for {company}.")

@tool
def calculate_risk_score(volatility: float, debt_ratio: float) -> str:
    """Calculates financial risk rating based on volatility and debt ratio.
    
    Args:
        volatility: Annualized stock volatility (e.g. 0.25 for 25%)
        debt_ratio: Debt to Equity ratio (e.g. 1.2)
    """
    score = (volatility * 50) + (debt_ratio * 25)
    if score > 50:
        return f"HIGH RISK (Score: {score:.1f})"
    elif score > 25:
        return f"MODERATE RISK (Score: {score:.1f})"
    else:
        return f"LOW RISK (Score: {score:.1f})"

def main():
    print("=" * 80)
    print("🤗 SMOLAGENTS POC 02: MULTI-AGENT DELEGATION (MANAGED AGENT)")
    print("   Manager CodeAgent Delegating Sub-Tasks to Specialized Agents")
    print("=" * 80 + "\n")

    model = LiteLLMModel(
        model_id="ollama_chat/qwen2.5:7b",
        api_base="http://localhost:11434"
    )

    # Sub-agent 1: News Analyst
    news_agent = CodeAgent(
        tools=[search_financial_news],
        model=model,
        name="news_analyst",
        description="Specialist agent that searches and summarizes financial news for companies."
    )

    managed_news_agent = ManagedAgent(
        agent=news_agent,
        name="news_analyst",
        description="Delegates requests for company market news and earnings summaries."
    )

    # Sub-agent 2: Risk Evaluator
    risk_agent = CodeAgent(
        tools=[calculate_risk_score],
        model=model,
        name="risk_evaluator",
        description="Specialist agent that computes risk ratings from financial metrics."
    )

    managed_risk_agent = ManagedAgent(
        agent=risk_agent,
        name="risk_evaluator",
        description="Delegates financial risk assessment calculations."
    )

    # Manager Agent
    manager_agent = CodeAgent(
        tools=[],
        managed_agents=[managed_news_agent, managed_risk_agent],
        model=model
    )

    query = "Analyze NVDA: get its recent earnings news from the news_analyst, and calculate risk for volatility 0.35 and debt ratio 0.8 using risk_evaluator."
    print(f"📌 Manager Query: {query}\n")

    result = manager_agent.run(query)
    print("\n" + "=" * 80)
    print(f"🎯 Final Multi-Agent Output:\n{result}")
    print("=" * 80)

if __name__ == "__main__":
    main()
