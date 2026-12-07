"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = 'Root cause: the config change was correct in every environment except the one with users in it.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
