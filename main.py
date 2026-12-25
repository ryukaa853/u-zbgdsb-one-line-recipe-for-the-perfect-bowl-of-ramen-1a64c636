import os

LINE = (
    "Fry 3 tbsp miso in 1 tbsp pork fat till mahogany; whisk into 400ml broth "
    "from 800g chicken wings+onion simmered 90min; boil 120g curly ramen 2min; "
    "top pork mince, corn, 6.5-min egg, scallions."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
