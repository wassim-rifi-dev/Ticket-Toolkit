import argparse
from tickets.service import run
from tickets.rules import RuleClassifier

classifier = RuleClassifier()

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

    if args.cmd == "analyze":
        run(args.csv, args.out, classifier)

if __name__ == "__main__" :
    main()