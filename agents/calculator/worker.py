import json
import os

# 1. Read the task passed to this worker
task = json.loads(os.environ.get("TASK_JSON", "{}"))

operation = task.get("operation")
values = task.get("values", [])

# 2. Define the tools this worker is allowed to execute
def calculate(operation, values):
    if not values:
        raise ValueError("No values provided")

    if operation == "add":
        return sum(values)

    elif operation == "subtract":
        result = values[0]
        for value in values[1:]:
            result -= value
        return result

    elif operation == "multiply":
        result = 1
        for value in values:
            result *= value
        return result

    elif operation == "divide":
        result = values[0]
        for value in values[1:]:
            if value == 0:
                raise ValueError("Division by zero")
            result /= value
        return result

    else:
        raise ValueError(f"Unsupported operation: {operation}")


# 3. Execute task and return structured result
try:
    result = calculate(operation, values)

    response = {
        "agent": "calculator",
        "status": "completed",
        "result": result
    }

except Exception as e:
    response = {
        "agent": "calculator",
        "status": "failed",
        "error": str(e)
    }

# 4. Output result in JSON format
print(json.dumps(response))
