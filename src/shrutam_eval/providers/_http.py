import os

import requests


def credential(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Set {name} before using this provider")
    return value


def post(url, **kwargs):
    # Don't follow redirects with credentials/audio or echo response bodies.
    try:
        response = requests.post(url, timeout=(10, 90), allow_redirects=False, **kwargs)
    except requests.Timeout:
        raise RuntimeError("Transcription request timed out") from None
    except requests.RequestException:
        raise RuntimeError("Transcription request failed") from None
    if response.status_code == 429:
        raise RuntimeError("Rate limited (429). Wait before retrying.")
    if not 200 <= response.status_code < 300:
        raise RuntimeError(f"Transcription failed (HTTP {response.status_code})")
    try:
        return response.json()
    except ValueError:
        raise RuntimeError("Invalid JSON response") from None


def transcript(payload, *path) -> str:
    try:
        for key in path:
            payload = payload[key]
    except (KeyError, TypeError, IndexError):
        raise RuntimeError("Missing transcript in response") from None
    if not isinstance(payload, str):
        raise RuntimeError("Invalid transcript in response")
    return payload
