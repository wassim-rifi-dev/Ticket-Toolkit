import argparse

def main() -> None:
    ...

parser = argparse.ArgumentParser(
    prog="ticket_toolkit",
    description="A CLI tool to clean, classify and analyze support tickets."
)

parser.add_subparsers(
    dict="cmd",
    required=True
)