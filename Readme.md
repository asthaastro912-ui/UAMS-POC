                         START
                           │
                           ▼
                  Initialize Request
                           │
                           ▼
                Structural Validation
                           │
            ┌──────────────┴──────────────┐
            │                             │
        Invalid                       Valid
            │                             │
            ▼                             ▼
     Request Changes          Configuration Validation
                                      │
                        ┌─────────────┴─────────────┐
                        │                           │
                    Invalid                     Valid
                        │                           │
                        ▼                           ▼
                 Request Changes             Retrieve SOP
                                                   │
                                                   ▼
                                            AI Validation
                                                   │
                                      ┌────────────┴────────────┐
                                      │                         │
                                  Needs Info                 Valid
                                      │                         │
                                      ▼                         ▼
                              Request Changes          Risk Assessment
                                                             │
                                                             ▼
                                                      Manager Approval
                                                     ┌───────────────┐
                                                     │               │
                                                 Rejected       Approved
                                                     │               │
                                                     ▼               ▼
                                                    END      Provision Planner
                                                                   │
                                               ┌───────────────────┴───────────────────┐
                                               │                   │                   │
                                         AUTO_PROVISION     MANUAL_PROVISION       FAILED
                                               │                   │                   │
                                               ▼                   ▼                   ▼
                                        Call Provision API   Create Jira      Notify User
                                               └───────────────────┬───────────────────┘
                                                                   ▼
                                                             Audit & Notify
                                                                   │
                                                                   ▼
                                                                  END

