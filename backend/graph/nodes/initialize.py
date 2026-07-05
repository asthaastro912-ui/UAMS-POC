from uuid import uuid4

def initialize(state):
    print("Initialize request")
    return{
        "request_id":str(uuid4()),
        "audit":[
            {
                "node":"Initialize"
            }
        ]
    }
