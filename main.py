import os

ENTRY = "Splatchwick: scattered showers of socks today, 100% chance your laundry finally comes home."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
