# Saved You the Last Biscuit: the polite note an AI agent leaves
# after deleting the production database by mistake.
import os

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "line.txt"), encoding="utf-8") as f:
    line = f.read().strip()

assert "\n" not in line, "exactly one line"
assert line.startswith("I'm terribly sorry"), "the agent apologises first"
assert "deleted production" in line, "it owns the mistake plainly"
assert "starting with yours" in line, "it offers to make it right"
assert 1 <= len(line) <= 200, "inside the gate's character limit"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
