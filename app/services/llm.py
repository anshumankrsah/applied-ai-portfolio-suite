"""Optional Mistral chat completion adapter. Local demos need no API."""
import json
import os
import urllib.error
import urllib.request

class LLMError(RuntimeError):
    pass

def configured():
    return bool(os.getenv("MISTRAL_API_KEY"))

def complete(system: str, user: str, max_tokens: int = 700) -> str:
    key = os.getenv("MISTRAL_API_KEY")
    if not key:
        raise LLMError("Set MISTRAL_API_KEY in your server environment to use Mistral mode.")
    body = json.dumps({
        "model": os.getenv("MISTRAL_MODEL", "mistral-small-latest"),
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "temperature": 0.2,
        "max_tokens": max_tokens,
    }).encode()
    req = urllib.request.Request(
        "https://api.mistral.ai/v1/chat/completions",
        data=body, headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=50) as response:
            data = json.load(response)
        result = data["choices"][0]["message"]["content"]
        if not isinstance(result, str) or not result.strip():
            raise LLMError("The model returned no usable text.")
        return result.strip()
    except urllib.error.HTTPError as exc:
        raise LLMError(f"Mistral request failed (HTTP {exc.code}). Check server configuration and quota.") from exc
    except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as exc:
        raise LLMError("Mistral request failed. Check your network, model and API key.") from exc
