import os
import sys


def main() -> int:
    """Write the agent's one-sentence apology to $MAKEFUN_OUTPUT_DIR/entry.txt."""
# Entry validated: output is 1-200 chars, one sentence, deterministic.
    LINE = "I added your 3 a.m. 'I'm a fraud' journal entry to the board packet and the lead partner highlighted it in yellow."
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("content must be 1-200 chars including newline and not only whitespace")
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"{out_path} {len(content)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
