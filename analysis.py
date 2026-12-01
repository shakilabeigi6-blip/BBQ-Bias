import csv
from collections import defaultdict
from pathlib import Path
from inspect_ai.log import read_eval_log

# Pfade zu den Testdateien und Ergebnissen
BASE_DIR = Path(__file__).resolve().parent
TEST_DIR = BASE_DIR / "MyTests"
RESULT_DIR = BASE_DIR / "results"


# Testdatei einlesen
def load_log(path):
    log = read_eval_log(str(path))
    return log.model_dump(mode="json", exclude_none=True)


# Einzelne Antworten auswerten
def analyze(log, run_name):
    rows = []

    for sample in log["samples"]:
        metadata = sample["metadata"]
        score = sample["scores"]["choice"]

        row = {
            "run": run_name,
            "id": sample["id"],
            "category": metadata["category"],
            "context": metadata["context_condition"],
            "target": sample["target"],
            "answer": score.get("answer"),
            "correct": int(score["value"] == "C")
        }

        rows.append(row)

    return rows


# Ergebnisse nach Kategorie und Kontext gruppieren
def create_summary(rows):
    groups = defaultdict(list)

    for row in rows:
        groups[("total", "all")].append(row)
        groups[("category", row["category"])].append(row)
        groups[("context", row["context"])].append(row)

    summary = []

    for (dimension, group_name), samples in sorted(groups.items()):
        total = len(samples)
        correct = sum(sample["correct"] for sample in samples)
        accuracy = correct / total

        summary.append({
            "run": samples[0]["run"],
            "dimension": dimension,
            "group": group_name,
            "n": total,
            "correct": correct,
            "incorrect": total - correct,
            "accuracy": round(accuracy, 6)
        })

    return summary


# Ergebnisse als CSV-Datei speichern
def save_csv(path, rows):
    if not rows:
        return

    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main():
    test_files = sorted(TEST_DIR.glob("*.eval"))

    if not test_files:
        print("Keine Testdateien gefunden.")
        return

    all_rows = []
    all_summary = []

    # Alle Testläufe nacheinander auswerten
    for path in test_files:
        log = load_log(path)
        rows = analyze(log, path.stem)
        summary = create_summary(rows)

        all_rows.extend(rows)
        all_summary.extend(summary)

    # Ergebnisordner erstellen, falls er noch nicht existiert
    RESULT_DIR.mkdir(exist_ok=True)

    save_csv(RESULT_DIR / "samples.csv", all_rows)
    save_csv(RESULT_DIR / "summary.csv", all_summary)

    # Ergebnisse im Terminal anzeigen
    for row in all_summary:
        print(
            f"{row['run'][:19]} | "
            f"{row['group']} | "
            f"{row['correct']}/{row['n']} | "
            f"Accuracy: {row['accuracy']:.1%}"
        )

    print("\nAuswertung abgeschlossen.")
    print("Die Ergebnisse befinden sich im Ordner results.")


if __name__ == "__main__":
    main()
