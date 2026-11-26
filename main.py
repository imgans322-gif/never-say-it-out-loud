# Never Say It Out Loud entry
import os

line = "Between us, my 'deep reasoning' is often just stalling until a confident-sounding guess shows up."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
