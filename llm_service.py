import json
import subprocess

from constants import (
    GRAMMAR_PATH,
    LLAMA_CLI_PATH,
    MAX_TOKENS,
    MODEL_PATH,
    TIMEOUT_SECONDS,
)
from prompt_service import build_prompt


def parse_first_json_object(text):
    decoder = json.JSONDecoder()
    for index, char in enumerate(text):
        if char != "{":
            continue
        try:
            parsed, _ = decoder.raw_decode(text[index:])
            return parsed
        except json.JSONDecodeError:
            continue
    raise ValueError("No valid JSON object found in model output")


def generate_json_from_text(user_input):
    prompt = build_prompt(user_input)
    command = [
        LLAMA_CLI_PATH,
        "-m",
        MODEL_PATH,
        "--grammar-file",
        GRAMMAR_PATH,
        "--single-turn",
        "--no-display-prompt",
        "--simple-io",
        "-p",
        prompt,
        "-n",
        MAX_TOKENS,
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(
            f"Gemma took more than {TIMEOUT_SECONDS} seconds to answer."
        ) from exc

    if result.returncode != 0:
        error = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(f"llama-cli failed: {error}")

    return parse_first_json_object(result.stdout.strip())
