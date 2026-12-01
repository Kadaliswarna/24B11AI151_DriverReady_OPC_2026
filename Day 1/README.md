# Day 1 - Agentic AI

This folder contains the Day 1 notebook: [agenticAI_Day1.ipynb](./agenticAI_Day1.ipynb).

## Overview

`agenticAI_Day1.ipynb` demonstrates basic LLM prompting and prompt-guard evaluation using Groq:

1. **Setup**: Installs `langchain_groq` and initializes `ChatGroq` (`openai/gpt-oss-120b`, `temperature=0`) using `GROQ_API_KEY` from Google Colab Secrets.
2. **System-Prompted Assistant**: Implements an `ask(question)` helper with a structured `SYSTEM` prompt for *Sweet Crumbs Home Bakery* (facts, rules, and <60-word response constraint).
3. **Prompt Guard Check**: Uses the `groq` SDK with `meta-llama/llama-prompt-guard-2-22m` to score a sample prompt-injection input.

## Requirements

- Google Colab (or Python environment with `langchain_groq` and `groq` installed)
- `GROQ_API_KEY` configured in Colab Secrets (or environment variables)
