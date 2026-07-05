from pprint import pprint

from graph.workflow import graph

initial_state = {

    "uploaded_excel":None,

    "request_id": "",

    "requester": "Astha",

    "resource": "Kafka",

    "request_type": "Producer Access",

    "uploaded_excel": None,

    "parsed_request": {},

    "structural_validation": {},

    "configuration_validation": {},

    "sop_chunks": [],

    "policy_chunks": [],

    "ai_validation": {},

    "risk": {},

    "approval": {},

    "provisioning": {},

    "jira": {},

    "audit": []

}

result = graph.invoke(initial_state)

print("\nFINAL STATE\n")

pprint(result)