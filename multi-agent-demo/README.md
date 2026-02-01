# Multi-Agent Demo

This project demonstrates a minimal multi-agent system in Python. It features three agents:

- **AccountInfoAgent**: Provides account information for a given account ID.
- **FundTransferAgent**: Simulates transferring funds between accounts.
- **OrchestratorAgent**: Coordinates the other two agents to perform a workflow (fetch account info and transfer funds).

## Structure

```
multi-agent-demo/
├── agents/
│   ├── account_info_agent.py
│   ├── fund_transfer_agent.py
│   └── orchestrator_agent.py
├── main.py
├── requirements.txt
```

## How to Run

1. Open a terminal and navigate to the project directory:
   ```bash
   cd multi-agent-demo
   ```
2. (Optional) Activate your virtual environment:
   ```bash
   source ../venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the main script:
   ```bash
   python main.py
   ```

## Output
The orchestration result (account info and fund transfer result) will be printed in your terminal.

---

This project is a great starting point for learning, prototyping, or extending to more advanced agent-based systems!
