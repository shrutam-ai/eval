import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Shrutam Eval")
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="Preview a benchmark command")
    run.add_argument("--providers", nargs="+", required=True, help="Provider names")
    run.add_argument("--dataset", required=True, help="Dataset name")
    parser.parse_args()
    print("Benchmarking is not implemented yet.")


if __name__ == "__main__":
    main()
