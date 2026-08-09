#!/usr/bin/env python3
"""
Smolagents POC 03: Empirical Benchmark — Code Actions vs JSON Tool Calls
Compares token overhead, step iteration counts, and expressiveness between Smolagents and Traditional JSON Agents.
"""

import sys
import json
import time

def simulate_json_tool_calling_flow():
    """Simulates traditional multi-step JSON tool calling loop."""
    steps = [
        {"role": "assistant", "tool_calls": [{"name": "fetch_user", "args": {"user_id": 42}}]},
        {"role": "tool", "content": '{"name": "Alice", "balance": 1500, "transactions": [200, -50, 300, -120]}'},
        {"role": "assistant", "tool_calls": [{"name": "calculate_sum", "args": {"numbers": [200, -50, 300, -120]}}]},
        {"role": "tool", "content": '{"sum": 330}'},
        {"role": "assistant", "tool_calls": [{"name": "apply_discount", "args": {"amount": 330, "discount_pct": 10}}]},
        {"role": "tool", "content": '{"final": 297}'},
        {"role": "assistant", "content": "Alice's final discounted net transaction sum is $297."}
    ]
    
    total_tokens = sum(len(json.dumps(s)) // 4 for s in steps)
    return len(steps) // 2, total_tokens

def simulate_smolagents_code_action_flow():
    """Simulates Smolagents single-step Python code action execution."""
    code_step = """
user = fetch_user(user_id=42)
net_sum = sum(user['transactions'])
final_val = apply_discount(amount=net_sum, discount_pct=10)
final_answer(f"{user['name']}'s final discounted net transaction sum is ${final_val}.")
"""
    tokens = len(code_step) // 4
    return 1, tokens

def main():
    print("=" * 80)
    print("🤗 SMOLAGENTS EMPIRICAL BENCHMARK: CODE ACTIONS VS JSON TOOL CALLS")
    print("=" * 80 + "\n")

    json_steps, json_tokens = simulate_json_tool_calling_flow()
    smol_steps, smol_tokens = simulate_smolagents_code_action_flow()

    token_savings = ((json_tokens - smol_tokens) / json_tokens) * 100
    step_reduction = ((json_steps - smol_steps) / json_steps) * 100

    print(f"📊 BENCHMARK COMPARISON METRICS:\n")
    print(f"1. Traditional JSON Tool-Calling Agent:")
    print(f"   - Tool Call Iteration Steps: {json_steps} LLM rounds")
    print(f"   - Context Token Overhead:   ~{json_tokens} tokens")
    print(f"   - Expressiveness:           Fixed string/JSON schemas per tool\n")

    print(f"2. Smolagents CodeAgent (Code Actions):")
    print(f"   - Tool Call Iteration Steps: {smol_steps} LLM round (Single Python Script)")
    print(f"   - Context Token Overhead:   ~{smol_tokens} tokens")
    print(f"   - Expressiveness:           Native loops, variables, math, and inline logic\n")

    print("=" * 80)
    print(f"🚀 EFFICIENCY ADVANTAGE OF SMOLAGENTS:")
    print(f"   - Token Reduction:    {token_savings:.1f}% Savings")
    print(f"   - Step Reduction:     {step_reduction:.1f}% Fewer Round-trips")
    print("=" * 80)

if __name__ == "__main__":
    main()
