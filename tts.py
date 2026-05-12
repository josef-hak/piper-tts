"""Text-to-Speech script using Piper TTS (offline, fast)."""

import argparse
import subprocess
import urllib.request
from pathlib import Path

MODELS_DIR = Path(__file__).parent / "models"
DEFAULT_MODEL = "en_US-amy-medium"
MODEL_BASE_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_US/amy/medium"


def download_model(model_name: str = DEFAULT_MODEL) -> Path:
    MODELS_DIR.mkdir(exist_ok=True)
    onnx_path = MODELS_DIR / f"{model_name}.onnx"
    json_path = MODELS_DIR / f"{model_name}.onnx.json"

    for path, filename in [(onnx_path, f"{model_name}.onnx"), (json_path, f"{model_name}.onnx.json")]:
        if not path.exists():
            url = f"{MODEL_BASE_URL}/{filename}"
            print(f"Downloading {filename}...")
            urllib.request.urlretrieve(url, path)

    return onnx_path


def text_to_speech(text: str, output: str = "output.wav", model: str = DEFAULT_MODEL, speed: float = 1.0) -> None:
    model_path = download_model(model)

    cmd = ["piper", "--model", str(model_path), "--output_file", output, "--length-scale", str(1.0 / speed)]

    result = subprocess.run(cmd, input=text, text=True, capture_output=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return

    print(f"Saved audio to {output}")


def main():
    parser = argparse.ArgumentParser(description="Convert text to speech using Piper TTS")
    parser.add_argument("text", nargs="?", help="Text to convert to speech")
    parser.add_argument("-o", "--output", default="output.wav", help="Output WAV file path (default: output.wav)")
    parser.add_argument("-f", "--file", help="Read text from a file instead")
    parser.add_argument("-s", "--speed", type=float, default=1.0, help="Speech speed multiplier (default: 1.0)")
    args = parser.parse_args()

    if args.file:
        with open(args.file) as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        parser.error("Provide text as an argument or use -f to read from a file")

    text_to_speech(text, args.output, speed=args.speed)


if __name__ == "__main__":
    main()
