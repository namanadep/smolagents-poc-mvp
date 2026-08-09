from smolagents import CodeAgent, LiteLLMModel, tool

@tool
def calculate_growth_rate(initial_value: float, final_value: float) -> float:
    """Calculates the percentage growth rate between two values.
    
    Args:
        initial_value: The starting number
        final_value: The ending number
    """
    return round(((final_value - initial_value) / initial_value) * 100, 2)

# LiteLLM format for Ollama chat completion
model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:7b",
    api_base="http://localhost:11434"
)

agent = CodeAgent(tools=[calculate_growth_rate], model=model, add_base_tools=False)

response = agent.run("What is the growth rate if sales went from 1500 to 2450?")
print("\n✅ Final Agent Answer:", response)
