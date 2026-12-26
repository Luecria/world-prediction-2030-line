"""A 2030 everyday-life prediction."""

import os

ENTRY = "In 2030, your fridge will return your groceries, your calendar will RSVP 'maybe' for you, and HR will confirm the standup was real—just not that you attended."

assert len(ENTRY) <= 180


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
# Entry polished after a first run.
# Entry polished after a first run.
# Entry polished after a first run.
