import readline
import sys
from pathlib import Path

INPUT_FILE = Path(__file__).resolve().parent / "input.txt"
FROM_FILE = False

def load_prompts():
    if not INPUT_FILE.is_file():
        sys.exit(f"Input file not found: {INPUT_FILE}")
    lines = INPUT_FILE.read_text(encoding="utf-8-sig").splitlines() + [""]
    prompts = []
    current = []
    for line in lines:
        if line.strip():
            current.append(line.strip())
        elif current:
            prompts.append(" ".join(current))
            current = []
    if not prompts:
        sys.exit(f"No prompts found in {INPUT_FILE}")
    return prompts

def choose_prompts(label):
    global FROM_FILE
    answer = input(f"{label} (use prompt list): ").strip()
    if answer:
        FROM_FILE = False
        return [answer]
    FROM_FILE = True
    return load_prompts()

def run_all(items, job):
    failed = []
    for number, item in enumerate(items, 1):
        prompt = item[0] if isinstance(item, tuple) else item
        print(f"\n=== Prompt {number} of {len(items)}: {prompt[:80]} ===")
        if not job(item):
            failed.append(number)
    if failed:
        sys.exit(f"Prompts that failed: {', '.join(str(number) for number in failed)}")
    print(f"\nAll {len(items)} prompts finished")
