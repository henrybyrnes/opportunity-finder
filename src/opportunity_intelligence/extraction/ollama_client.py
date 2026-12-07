"""Client for communicating with a local Ollama model."""

import ollama


DEFAULT_MODEL = "gemma4:12b"


def generate_response(
    prompt: str,
    model: str = DEFAULT_MODEL,
    response_format: dict | str | None = None
) -> str:
    """Send one prompt to Ollama and return its text response.

    ``response_format`` is forwarded only when requested, preserving Ollama's
    normal response behavior for callers that do not need constrained output.
    """

    request_options = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "think": False
    }

    if response_format is not None:
        request_options["format"] = response_format

    # Disable the separate reasoning channel so callers receive only the
    # model's user-facing response content.
    response = ollama.chat(**request_options)

    return response.message.content.strip()