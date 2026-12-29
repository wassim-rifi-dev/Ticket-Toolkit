import argparse

parser = argparse.ArgumentParser(
    prog="tickets",
    description="A CLI tool to clean, classify and analyze support tickets."
)

subparsers = parser.add_subparsers(
    dest="cmd",
    required=True
)

analyze_parser = subparsers.add_parser(
    "analyze",
    help="Analyze support tickets from a CSV file."
)

analyze_parser.add_argument(
    "csv",
    help="Path to the input CSV file."
)

analyze_parser.add_argument(
    "--out",
    default="data/out",
    help="Output directory (default: data/out)."
)

def main() -> None:
    args = parser.parse_args()

    print(f"Command: {args.command}")
    print(f"CSV file: {args.csv}")
    print(f"Output directory: {args.out}")

if __name__ == "__main__" :
    main()