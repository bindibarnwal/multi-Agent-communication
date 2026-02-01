from agents.base_agent import MCPAgent

class FundTransferAgent(MCPAgent):
    def __init__(self, context: dict):
        super().__init__(
            agent_id="FundTransferAgent",
            description="Handles fund transfers"
        )
        self.context = context

    def transfer_funds(self, from_account: str, to_account: str, amount: float) -> dict:
        accounts = self.context["accounts"]

        if from_account not in accounts or to_account not in accounts:
            return {"error": "Invalid account"}

        if accounts[from_account]["balance"] < amount:
            return {"error": "Insufficient balance"}

        accounts[from_account]["balance"] -= amount
        accounts[to_account]["balance"] += amount

        return {
            "status": "success",
            "from": from_account,
            "to": to_account,
            "amount": amount
        }
