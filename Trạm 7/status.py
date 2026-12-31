
def check_status(message):
    if not isinstance(message, list) or len(message) != 3:
        return {
            "status": 400,
            "response": "Invalid input or format"
        }

    x, operator, z = message

    if not (
        isinstance(x, (int, float))
        and not isinstance(x, bool)
        and isinstance(z, (int, float))
        and not isinstance(z, bool)
    ):
        return {
            "status": 400,
            "response": "Invalid input or format"
        }

    if operator == "+":
        return {
            "status": 200,
            "response": x + z
        }

    elif operator == "/":
        if z == 0:
            return {
                "status": 400,
                "response": "Cannot divide by zero"
            }
        else:
            return {
                "status": 200,
                "response": x / z
            }

    return {
        "status": 400,
        "response": "Unsupported operator"
    }


message = [1, "/", 0]
response = check_status(message)
print(response)
