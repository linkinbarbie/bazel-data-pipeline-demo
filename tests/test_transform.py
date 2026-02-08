import json
import os
import extract
import transform


def test_transform_doubles_values(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    extract.extract()
    transform.transform()

    with open("clean.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    assert [row["value"] for row in data] == [20, 40, 60]
    assert os.path.exists("clean.json")
