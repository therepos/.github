"""Project check: python3 check.py. Prints each problem and exits 1 when there is one."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent
problems = []

for f in sorted((ROOT / "web").glob("*.js")):
    for n, line in enumerate(f.read_text().splitlines(), 1):
        # Button labels start with a capital
        for label in re.findall(r"<button[^>]*>([^<$]+)</button>", line):
            if not label[0].isupper():
                problems.append(f"{f.name}:{n}: button label '{label}' starts with a small letter")

print("\n".join(problems) or "All good")
sys.exit(bool(problems))
