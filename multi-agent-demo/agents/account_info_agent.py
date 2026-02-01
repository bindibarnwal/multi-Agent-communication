from agents.base_agent import MCPAgent

class AccountInfoAgent(MCPAgent):
    def __init__(self, context: dict):
        super().__init__(
            agent_id="AccountInfoAgent",
            description="Fetches account information from MCP context"
        )
        self.context = context

    def get_account_info(self, account_id: str) -> dict:
        accounts = self.context["accounts"]
        return accounts.get(account_id, {"error": "Account not found"})
