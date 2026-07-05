def route_structural_validation(state):

    if state["structural_validation"]["passed"]:
        return "configuration_validation"
    
    return "request_changes"

def route_configuration_validation(state):

    if state["configuration_validation"]["passed"]:
        return "knowledge_retrieval"
    return "request_changes"

def route_ai_validation(state):

    if state["ai_validation"]["passed"]:
        return "risk_assessment"
    return "request_changes"

def route_approval(state):
    if state["approval"]["status"] == "APPROVED":
        return "provision_planner"
    return "end"

def route_provision(state):
    mode = state["provisioning"]["mode"]

    if mode == "AUTO_PROVISION":
        return "automation"
    elif mode == "MANUAL_PROVISION":
        return "jira"
    else:
        return "end"

