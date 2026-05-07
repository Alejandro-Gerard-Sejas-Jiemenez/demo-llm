import json

from llm_service import generate_json_from_text
from validation_service import validate_action


def main():
    user_input = input("Enter a natural language request: ").strip()

    if not user_input:
        print("NO")
        print("Empty prompt.")
        return

    try:
        parsed = generate_json_from_text(user_input)
    except Exception as exc:
        print("NO")
        print(exc)
        return

    print(json.dumps(parsed, indent=2))

    is_valid, message = validate_action(parsed)
    print("YES" if is_valid else "NO")
    print(message)


if __name__ == "__main__":
    main()
