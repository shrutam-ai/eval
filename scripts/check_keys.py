from pathlib import Path

from dotenv import dotenv_values


def main() -> None:
    path = Path(__file__).resolve().parents[1] / ".env"
    values = dotenv_values(path, interpolate=False)
    for name in ("SARVAM_API_KEY", "DEEPGRAM_API_KEY", "GNANI_API_KEY", "HF_TOKEN"):
        print(f"{name}: {'YES' if values.get(name) else 'NO'}")


if __name__ == "__main__":
    main()
