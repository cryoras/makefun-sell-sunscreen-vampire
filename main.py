import os

ENTRY = "Vampire, this sunscreen gets you to your child's noon school play; one bottle costs less than another century of saying you have a cough."
MAX_CHARS = 199
assert 1 <= len(ENTRY) <= MAX_CHARS
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "wb") as entry_file:
    entry_file.write(ENTRY.encode("utf-8"))
