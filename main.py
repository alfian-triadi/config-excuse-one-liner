import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Hello world took one line; the 400-line config makes it look billable.\n")
