import os

# Last-cookie defence: I nobly absorbed 100% of the cookie risk so Santa could keep his 0% incident rate.
TEXT = "I ate the last Christmas cookie as Santa's taste-tester; safety first, crumbs second, heroism third."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
