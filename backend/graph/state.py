from typing import TypedDict, List, Dict, Any, Optional

class UAMSState(TypedDict):

    uploaded_excel: str| None
    parsed_request: dict

    #request metadata
    request_id: str
    requester: str

    #UI input 
    resource: str
    request_type: str
    uploaded_excel: Optional[Any]

    #Parsed request
    parsed_request: Dict[str,Any]

    #validation
    structural_validation:Dict[str,Any]
    config_validation:Dict[str,Any]
    ai_validation:Dict[str,Any]

    #knowledge
    sop_chunks:List[str]
    policy_chunks:List[str]

    #risk
    risk:Dict[str,Any]

    #manager approval
    manager_approval: Dict[str,Any]

    #provision planning
    provisioning: Dict[str,Any]

    #ticket
    jira: Dict[str,Any]

    #audit
    audit:Dict[str,Any]

