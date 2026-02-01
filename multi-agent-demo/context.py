def create_context():
    return {
        "accounts": {
            "12345": {"account_id": "12345", "account_name": "John Doe", "balance": 1000.0},
            "67890": {"account_id": "67890", "account_name": "Jane Smith", "balance": 2000.0},
        },
        "messages": [],
        "last_result": None
    }
