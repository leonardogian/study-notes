"""
File Handling in Python
"""

from pathlib import Path
import json
import csv

# Reading files
with open("example.txt", "r") as f:
    content = f.read()          # Read entire file
    # lines = f.readlines()     # Read as list of lines

# Writing files
with open("output.txt", "w") as f:
    f.write("Hello, World!\n")
    f.writelines(["Line 1\n", "Line 2\n"])

# Appending
with open("output.txt", "a") as f:
    f.write("Appended line\n")

# Using pathlib (modern approach)
path = Path("data/file.txt")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text("Content here")
content = path.read_text()

# JSON handling
data = {"name": "Leonardo", "age": 25}

# Write JSON
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

# Read JSON
with open("data.json", "r") as f:
    loaded = json.load(f)

# CSV handling
rows = [
    ["name", "age", "city"],
    ["Alice", 25, "NYC"],
    ["Bob", 30, "LA"]
]

# Write CSV
with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# Read CSV
with open("data.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], row["age"])

# Updated: 2024-04-11
