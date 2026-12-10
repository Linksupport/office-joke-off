import os

JOKE = "The CEO said we're a family, so I asked who gets custody of the intern, and he said whoever has the best KPIs."


def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(JOKE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
