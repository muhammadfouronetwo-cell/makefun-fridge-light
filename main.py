# Entry for make.fun bounty u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.
# Judge criteria: fridge light at 3 a.m., 160 chars or fewer, concrete
# leftover, the excuse in the moment, who gets blamed at breakfast,
# turn on the last clause. Labeled tiramisu, freshness excuse, dog blamed.
# Revised after local test: kept 114 chars, under the 160 cap.
import os
ENTRY = "3 a.m.: he ate his sister's labeled tiramisu 'to check it hadn't gone off,' and at breakfast the dog will confess."
MAX_CHARS = 160
def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars): {ENTRY}")
if __name__ == "__main__":
    main()
