"""Multimodal document extraction stub."""

from __future__ import annotations
import argparse

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", default="sample.pdf")
    args = parser.parse_args()
    print("Multimodal Docs AI starter")
    print("Extract text, tables, and image notes from:", args.file)

if __name__ == "__main__":
    main()
