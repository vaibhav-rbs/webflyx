import argparse
from lib.semantic_search import (
    verify_model,
    embed_text
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Semantic Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    subparsers.add_parser("verify", help="verify model details")

    embed = subparsers.add_parser("embed-text", help="generate embeddings")
    embed.add_argument("text", type=str, help="text")

    args = parser.parse_args()

    match args.command:
        case "verify":
            verify_model()
        case "embed-text":
            embed_text(args.text)
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()