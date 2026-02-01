from agents.base_agent import MCPAgent
from agents.account_info_agent import AccountInfoAgent
from agents.fund_transfer_agent import FundTransferAgent

class OrchestratorAgent(MCPAgent):
    def __init__(self, context: dict):
        super().__init__(
            agent_id="OrchestratorAgent",
            description="Coordinates agents using MCP and A2A"
        )
        self.context = context
        self.account_agent = AccountInfoAgent(context)
        self.transfer_agent = FundTransferAgent(context)

    def orchestrate_transfer(self, from_account: str, to_account: str, amount: float) -> dict:
        # A2A-style message
        self.context["messages"].append({
            "from": self.agent_id,
            "to": "AccountInfoAgent",
            "action": "fetch_accounts"
        })

        from_info = self.account_agent.get_account_info(from_account)
        to_info = self.account_agent.get_account_info(to_account)

        transfer_result = self.transfer_agent.transfer_funds(
            from_account, to_account, amount
        )

        result = {
            "from_account_info": from_info,
            "to_account_info": to_info,
            "transfer_result": transfer_result
        }

        self.context["last_result"] = result
        return result
