from context import create_context
from agents.orchestrator_agent import OrchestratorAgent

def main():
    context = create_context()
    orchestrator = OrchestratorAgent(context)

    result = orchestrator.orchestrate_transfer(
        "12345", "67890", 200.0
    )

    print("\n--- Orchestration Result ---")
    print(result)

    print("\n--- Updated Accounts ---")
    print(context["accounts"])

if __name__ == "__main__":
    main()
