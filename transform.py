import json


def transform():
    with open("raw.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    for row in data:
        row["value"] = row["value"] * 2
    with open("clean.json", "w", encoding="utf-8") as f:
        json.dump(data, f)
    print("Wrote clean.json")


if __name__ == "__main__":
    transform()
