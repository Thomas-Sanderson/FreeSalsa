# Minimal CLI stub for FreeSalsa
# Usage (example):
#   python -m freesalsa.cli run "Summarize the Known-As in 3 bullets"
#   python -m freesalsa.cli recenter

import argparse
from rich import print

def run_task(prompt: str):
    print("[bold]Freisasse[/bold]: (stub) I would respond to:", prompt)
    print("Note: connect this stub to your local runtime (e.g., Ollama) and your prompt stack.")

def recenter():
    print("Recenter: modes/assumptions cleared. Back to defaults.")

def main():
    parser = argparse.ArgumentParser(prog="freesalsa")
    sub = parser.add_subparsers(dest="cmd")
    p_run = sub.add_parser("run", help="Run a prompt through the persona stack (stub)")
    p_run.add_argument("prompt", nargs="+", help="Your prompt")
    sub.add_parser("recenter", help="Reset modes/assumptions (stub)")
    sub.add_parser("eval", help="Run diagnostics (stub)")

    args = parser.parse_args()
    if args.cmd == "run":
        run_task(" ".join(args.prompt))
    elif args.cmd == "recenter":
        recenter()
    elif args.cmd == "eval":
        print("Eval: run style-swap, citation-force, protocol-break, decoding-adjust, hold-out data (stub).")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
