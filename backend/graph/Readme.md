
START
 │
 ▼
Initialize Request
 │
 ▼
Structural Validation
 │
 ├─────────────── Invalid ───────────────► END
 │
 ▼
Configuration Validation
 │
 ├─────────────── Invalid ───────────────► END
 │
 ▼
Retrieve SOP
 │
 ▼
AI Validation
 │
 ├──────────── Needs Changes ───────────► END
 │
 ▼
Risk Assessment
 │
 ▼
 Approval
 │
 ├──────────── Rejected ────────────────► END
 │
 ▼
Provision Planner
 │
 ├──── AUTO_PROVISION ─────► Automation Node
 │
 ├──── MANUAL_PROVISION ───► Jira Node
 │
 └──── FAILED ─────────────► END
            │
            ▼
        Audit Logger
            │
            ▼
           END



Initialize

Returns

{
    "request_id": "...",
    "audit": []
}
Structural Validation

Returns

{
    "passed": True,
    "errors": []
}
Configuration Validation

Returns

{
    "passed": True,
    "errors": []
}
Retrieve SOP

Returns

{
    "sop_chunks": [],
    "policy_chunks": []
}
AI Validation

Returns

{
    "passed": True,
    "recommendation": "...",
    "missing_information": []
}
Risk

Returns

{
    "score": 78,
    "level": "HIGH",
    "reasons": []
}
Approval

Returns

{
    "status": "APPROVED"
}
Provision Planner

Returns

{
    "mode": "AUTO_PROVISION"
}

Possible values

AUTO_PROVISION

MANUAL_PROVISION

FAILED
Automation

Returns

{
    "api_called": True
}
Jira

Returns

{
    "ticket": "JIRA-102"
}
Audit

Returns

{
    "status": "SUCCESS"
}


I want every node to return two pieces of information:

Business output (e.g., risk.score, validation.errors)
Execution metadata

For example:

{
    "business_output": {
        "passed": True
    },
    "execution": {
        "node": "StructuralValidation",
        "timestamp": "...",
        "duration_ms": 12
    }
}



parsed_request = {
    "employee_id": "EMP123",
    "employee_name": "Astha",
    "email": "astha@company.com",
    "resource": "Kafka",
    "access_type": "Producer",
    "environment": "PROD",
    "topic": "payments",
    "duration": "30 Days",
    "business_justification": "Payment microservice"
}