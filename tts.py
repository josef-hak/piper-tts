"""Simple Text-to-Speech script that converts English text to MP3."""

import argparse
from gtts import gTTS


def text_to_mp3(text: str, output: str = "output.mp3", lang: str = "en") -> None:
    tts = gTTS(text=text, lang=lang)
    tts.save(output)
    print(f"Saved audio to {output}")


def main():
    parser = argparse.ArgumentParser(description="Convert English text to MP3 speech")
    parser.add_argument("text", nargs="?", help="Text to convert to speech")
    parser.add_argument("-o", "--output", default="output.mp3", help="Output MP3 file path (default: output.mp3)")
    parser.add_argument("-f", "--file", help="Read text from a file instead")
    args = parser.parse_args()

    if args.file:
        with open(args.file) as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        parser.error("Provide text as an argument or use -f to read from a file")

    text_to_mp3(text, args.output)


if __name__ == "__main__":
    main()
