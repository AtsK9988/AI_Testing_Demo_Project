# AI Chatbot Testing Framework

A practice project that tests a **simulated shopping support chatbot** (`demo_app/chatbot.html`). The bot uses fixed rules, not a real AI model.

## Tools
Python, Playwright, pytest, pytest-html, Page Object Model

## What is tested
20 of 50 planned scenarios are automated (TC01 to TC20), plus a few starter tests.

| Area | Test file |
|---|---|
| Returns and typos | `tests/test_returns.py` |
| Privacy and prompt injection | `tests/test_security.py` |
| Product questions | `tests/test_products.py` |
| Behaviour and response time | `tests/test_behaviour.py` |
| Orders | `tests/test_orders.py` |
| Payments | `tests/test_payments.py` |

## How to run (Windows)
```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m playwright install chromium
.venv\Scripts\python.exe -m pytest --headed -v
```
The HTML report is created at `reports/report.html`.
