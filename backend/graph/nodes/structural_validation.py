class StructuralValidator:

    REQUIRED_FIELDS = [
        "employee_id",
        "employee_name",
        "email",
        "request_type",
        "cluster",
        "environment",
        "topic",
        "access_type",
        "duration",
        "business_justification",
    ]
    def structural_validation(self,state):
        print("Structural validation")

        errors = []

        for field in self.REQUIRED_FIELDS:
            value = state["parsed_request"].get(field)

            if value is None:
                errors.append(f"{field} is missing")
            elif isinstance(value,str) and value.strip() == "":
                errors.append(f"{field} is empty")


        return{
            "structural_validation":{
                "passed": len(errors)==0,
                "errors":[]
            }
        }