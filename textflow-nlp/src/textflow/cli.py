"""Command-line entry point for TextFlow."""

import argparse
import json
from pathlib import Path

from .pipeline import analyze_text


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the TextFlow baseline analyzer.")
    parser.add_argument("file", type=Path, help="Path to a UTF-8 text file")
    parser.add_argument("--top-k", type=int, default=10, help="Number of frequent terms")
    args = parser.parse_args()

    text = args.file.read_text(encoding="utf-8")
    print(json.dumps(analyze_text(text, top_k=args.top_k), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
