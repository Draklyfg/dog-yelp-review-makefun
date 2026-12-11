import os

ENTRY = "3 stars: he leaves wolf documentaries on for 8 hours so I won't feel alone, then wonders why I guard the hallway — I stay because his lap has no wolves."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
