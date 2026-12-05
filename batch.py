import readline
import sys
from pathlib import Path
from settings import INPUT_FILE, STOP_FILE

INPUT_FILE = Path(__file__).resolve().parent / INPUT_FILE
STOP_FILE = Path(__file__).resolve().parent / STOP_FILE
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

def choose_prompts(label, first_only=False):
    global FROM_FILE
    hint = "use first list prompt" if first_only else "use prompt list"
    answer = input(f"{label} ({hint}): ").strip()
    if answer:
        FROM_FILE = False
        return [answer]
    FROM_FILE = True
    prompts = load_prompts()
    return prompts[:1] if first_only else prompts

def stop_requested():
    return STOP_FILE.is_file()

def run_all(items, job):
    failed = []
    stopped = False
    for number, item in enumerate(items, 1):
        if stop_requested():
            print(f"\nStop file {STOP_FILE.name} found, not starting job {number} of {len(items)}")
            stopped = True
            break
        print(f"\n=== Job {number} of {len(items)} ===")
        if not job(item):
            failed.append(number)
    if failed:
        sys.exit(f"Jobs that failed: {', '.join(str(number) for number in failed)}")
    if stopped:
        print("Stopped early, remove the stop file before the next run")
        return
    print(f"\nAll {len(items)} jobs finished")
