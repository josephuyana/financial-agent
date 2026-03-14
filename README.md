# Financial Agent

A conversational AI agent that answers natural-language questions about stocks and companies using real-time financial data. You type a question like "What is Apple's stock price?" and the agent uses LLM tool-calling to decide which data sources to query, fetches the data, and returns a coherent cited answer.

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Background

This project uses an agentic AI architecture with function-calling: the LLM decides which tools to invoke (e.g. `get_stock_price`, `get_company_info`), the runtime dispatches those calls to real data sources, and the model synthesizes the results into a natural-language answer. Financial data is provided by yfinance (no API key required).

## Install

```bash
cd financial-agent
uv sync
cp .env.example .env
# Edit .env and set your OPENAI_API_KEY
```

## Usage

```bash
uv run financial-agent
```

Example session:

```
Financial Agent — Ask questions about stocks and companies.
Examples: 'What is Apple's stock price?', 'Tell me about Microsoft.'
Type 'quit' or 'exit' to stop. Press Ctrl+C to interrupt.

You: What is Apple's stock price?
  → Calling get_stock_price(ticker='AAPL')

Agent: Apple (AAPL) is currently trading at $XXX.XX per share...
```

## Architecture

The agent runs a loop: it sends the user question (and any prior tool results) to the model, which may respond with tool calls. Each tool call is dispatched to one of four functions:

- **get_stock_price** – Current price, previous close, day high/low, volume
- **get_company_info** – Name, sector, industry, description, market cap
- **get_earnings** – Revenue, net income, EPS
- **get_news** – Recent headlines

Results are appended to the conversation and the loop repeats until the model returns a final answer with no tool calls.

## Contributing

Contributions welcome. Please use [Conventional Commits](https://www.conventionalcommits.org/). Install pre-commit hooks:

```bash
uv run pre-commit install
```

## License

MIT
