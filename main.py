import os

# Revision: exact 2:04 AM and "standing in my light" sharpen the
# years-long grudge and the final thank-you to the rival microwave.
ENTRY = (
    "Eleven years I kept your mother's soup marked 'for later'; "
    "at 2:04 AM you ate it standing in my light, then thanked the microwave."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
