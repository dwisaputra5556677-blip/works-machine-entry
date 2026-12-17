import os
ENTRY = "It works on my machine because my machine has seen things, installed things, and agreed never to speak of the missing steps again."
def validate(entry):
    assert 1 <= len(entry) <= 280, "gate 1-280 chars"
    assert entry.strip(), "not blank"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
