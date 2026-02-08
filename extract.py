import json


def extract():
    data = [
        {"id": 1, "value": 10},
        {"id": 2, "value": 20},
        {"id": 3, "value": 30},
    ]
    with open("raw.json", "w", encoding="utf-8") as f:
        json.dump(data, f)
    print("Wrote raw.json")


if __name__ == "__main__":
    extract()
