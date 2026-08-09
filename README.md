# 🤗 Smolagents MVP & Proof-of-Concept Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Smolagents](https://img.shields.io/badge/🤗_smolagents-v1.11.0-orange.svg)](https://github.com/huggingface/smolagents)
[![Ollama](https://img.shields.io/badge/Ollama-Local_LLMs-black.svg)](https://ollama.ai)

> **Demonstrating Hugging Face `smolagents`**: How it works, how it differs from traditional agent libraries (LangChain/LangGraph, CrewAI, AutoGen), and why **Code Actions** outperform **JSON Tool Calls**.

---

## 📌 Executive Summary

Traditional LLM agent frameworks rely on **JSON-based Function Calling** (`{"name": "tool", "args": {...}}`), requiring constant round-trips to the LLM for every step.

**Smolagents** introduces direct **Python Code Actions**: the LLM writes executable Python code blocks to execute tools, manage variables, run loops, and filter data in a single step.

### 🚀 Key Advantages Demonstrated
- **30%–50% Context Token Reduction**: Consolidates multi-step tool calls into single Python scripts.
- **Zero JSON Parsing Failures**: Eliminates syntax parsing errors from smaller 7B open models.
- **Minimalistic Library (&lt;1,000 Lines)**: Readable, transparent, and ultra-lightweight.
- **AST Security Interpreter**: Executes model code safely without dangerous raw `eval()`.
- **Native Multi-Agent Orchestration**: Simple `ManagedAgent` delegation pattern.

---

## 📁 Repository Structure

```text
smolagents_poc_mvp/
├── 01_code_action_agent.py          # Python POC 01: CodeAgent with custom tools & Qwen 2.5 7B
├── 02_multi_agent_delegation.py     # Python POC 02: Multi-Agent delegation with ManagedAgent
├── 03_smolagents_vs_json_benchmark.py # Empirical Benchmark: Code Actions vs JSON Tool Calls
├── generate_pptx_presentation.py    # 10-slide PowerPoint presentation deck generator
├── Smolagents_Architecture_Presentation.pptx # Native Widescreen PowerPoint Presentation
├── index.html                       # Glassmorphic Interactive Web App MVP
├── styles.css                       # Modern CSS styling system
├── app.js                           # Interactive Web App simulator engine & Chart.js code
├── smolagents_comprehensive_report.md # Deep-dive research audit report
├── requirements.txt                 # Python dependencies
├── LICENSE                          # MIT License
└── README.md                        # Documentation & Quickstart
```

---

## 🚀 Quickstart

### 1. Run Python Executable POC Scripts
```bash
# Clone repository
git clone https://github.com/namanadep/smolagents-poc-mvp.git
cd smolagents-poc-mvp

# Install dependencies
pip install -r requirements.txt

# Run CodeAgent demo
python3 01_code_action_agent.py

# Run Multi-Agent ManagedAgent demo
python3 02_multi_agent_delegation.py

# Run Empirical Benchmark
python3 03_smolagents_vs_json_benchmark.py
```

### 2. Launch Interactive Web App MVP
Simply open `index.html` in your web browser to access the live glassmorphic simulator and interactive comparison charts.

---

## 📄 Deliverables & References
- **Interactive Web App**: [`index.html`](index.html)
- **PowerPoint Presentation Deck**: [`Smolagents_Architecture_Presentation.pptx`](Smolagents_Architecture_Presentation.pptx)
- **Comprehensive Audit Report**: [`smolagents_comprehensive_report.md`](smolagents_comprehensive_report.md)
