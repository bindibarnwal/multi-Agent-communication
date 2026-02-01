# agents/base_agent.py

class MCPAgent:
    def __init__(self, agent_id: str, description: str):
        self.agent_id = agent_id
        self.description = description
