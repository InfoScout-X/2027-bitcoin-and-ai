"""One Line for 2027: Bitcoin and AI.

Writes one line: an honest prediction about Bitcoin and AI agents in 2027.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace. [edit-fix]
Revised: prediction stays honest and specific instead of hedging both ways. [edit-fix]
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "By the end of 2027, Bitcoin will still be the asset everyone argues about, and AI agents will quietly do the arguing — and the trading — for them."


# Edit-fix pass 2: second comment-only touch, no code changed.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
