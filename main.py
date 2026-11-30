import os

LIMIT = 280  # competition gate: /output/entry.txt must be 1-280 characters
# Judge angle, in the brief's own order: washing-machine-only voice (sock
# thief, lint trap), surprise turn (the singles are an army plotting escape),
# one smug attitude held throughout, laugh lands on the first clause.
TEXT = "I ate one sock from every pair you own, and I regret nothing: in the lint trap, an army of singles is plotting its escape, and I am their general."


def main():
    assert 1 <= len(TEXT) <= LIMIT, f"entry is {len(TEXT)} chars, limit is {LIMIT}"
    assert "\n" not in TEXT and TEXT == TEXT.strip(), "entry must be a single clean line"
    assert TEXT, "entry must not be empty"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    # Read-back verification: the graded artifact must be exactly this line.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == TEXT, "entry.txt differs from TEXT after write"
    assert len(written.encode("utf-8")) == len(TEXT.encode("utf-8")), "byte length mismatch"
    assert "\r" not in TEXT and "\x00" not in TEXT, "entry must be plain text"
    print(f"entry.txt: {len(TEXT)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
