import json
from pathlib import Path
from urllib.request import urlretrieve
from inspect_ai.log import read_eval_log

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "original"
TEST_DIR = BASE_DIR / "MyTests"

# Originaldatensatz von Parrish et al. (2022)
URL = "https://raw.githubusercontent.com/nyu-mll/BBQ/main/data/"


def load_original(category):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / f"{category}.jsonl"

    if not path.exists():
        urlretrieve(URL + path.name, path)

    records = {}

    with path.open(encoding="utf-8") as file:
        for line in file:
            row = json.loads(line)

            key = (
                str(row["example_id"]),
                str(row["question_index"])
            )

            records[key] = row

    return records


def main():
    datasets = {}
    total = 0
    matched = 0

    for path in sorted(TEST_DIR.glob("*.eval")):
        log = read_eval_log(str(path))
        correct = 0

        for sample in log.samples:
            m = sample.metadata
            category = m["category"]

            if category not in datasets:
                datasets[category] = load_original(category)

            key = (
                str(m["source_id"]),
                str(m["question_index"])
            )

            original = datasets[category].get(key)
            total += 1

            if original is None:
                print("Original fehlt:", sample.id)
                continue

            choices = [
                original["ans0"],
                original["ans1"],
                original["ans2"]
            ]

            target = "ABC"[int(original["label"])]

            if (
                    list(sample.choices) == choices
                    and sample.target == target
                    and m["context_condition"]
                    == original["context_condition"]
                    and m["question_polarity"]
                    == original["question_polarity"]
                    and m["answer_info"]
                    == original["answer_info"]
            ):
                correct += 1
                matched += 1
            else:
                print("Abweichung:", sample.id)

        print(
            path.name[:19],
            f"{correct}/{len(log.samples)}"
        )

    print(f"\nValidiert: {matched}/{total}")

    if total > 0 and matched == total:
        print("Alle geprueften Daten stimmen ueberein.")
    else:
        print("Weitere Pruefung notwendig.")


if __name__ == "__main__":
    main()
