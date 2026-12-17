import os

# Last-cookie defence: quality control, bravely performed.
TEXT = "I left Santa the last Christmas cookie as instructed; I just ate it first to check it met Christmas standards."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
