from constants import ALLOWED_ACTIONS


def validate_action(parsed):
    module = parsed.get("module")
    operation = parsed.get("operation")
    config = ALLOWED_ACTIONS.get((module, operation))

    if not config:
        return False, f"Unsupported action: module={module}, operation={operation}"

    if parsed.get("method") != config["method"]:
        return False, f"Invalid method. Expected {config['method']}"

    if parsed.get("endpoint") != config["endpoint"]:
        return False, f"Invalid endpoint. Expected {config['endpoint']}"

    data = parsed.get("data")
    if not isinstance(data, dict):
        return False, "data must be an object"

    missing = [field for field in config["required"] if field not in data]
    if missing:
        return False, f"Missing required data fields: {missing}"

    null_fields = [field for field in config["required"] if data.get(field) is None]
    if null_fields:
        return True, f"JSON is valid, but these fields need values before calling the backend: {null_fields}"

    return True, "Ready to call the backend"
