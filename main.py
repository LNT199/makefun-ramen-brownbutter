from pathlib import Path

ENTRY = "Simmer 500ml chicken stock with ginger and garlic 10m, whisk in 2T miso, 1T soy, 1t sesame oil, cook 120g ramen 90s in it, top with 6½m egg, scallions, chili crisp, brown butter and charred corn."

if __name__ == "__main__":
    print(ENTRY)
    try:
        Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
