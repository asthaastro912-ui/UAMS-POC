def audit(state):
    print("audit")
    return {
        "audit": state["audit"] +
        [
            {
                "node":"audit"
            }
        ]
    }