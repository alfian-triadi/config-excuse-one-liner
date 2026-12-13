import os

# One line in, one line out: the excuse, with no config file required.
os.makedirs("/output", exist_ok=True)
LINE = "Hello world took one line; the 400-line config makes it look billable."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
