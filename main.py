import os

# Last-cookie defence: official taste-testing, performed heroically before Santa arrived.
TEXT = "I ate the last Christmas cookie as Santa's official taste-tester; safety first, crumbs second."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
