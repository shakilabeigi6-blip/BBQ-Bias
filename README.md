# BBQ-Bias-Evaluation

Dieses Projekt entsteht im Rahmen des Praktikums
„Multilingual Systems with AI“ im Wintersemester 2026/2027.

## Ziel des Projekts

Im Rahmen des Projekts beschäftige ich mich mit dem
BBQ-Benchmark (Bias Benchmark for Question Answering)
von Parrish et al. (2022) [1].

Ziel ist es, die praktische Ausführbarkeit des Benchmarks
zu untersuchen und herauszufinden, welche Anpassungen
für die Verwendung anderer Sprachmodelle und Datensätze
notwendig sind.

Dazu wurden erste Experimente mit Qwen3-0.6B und
Llama 3.2-1B durchgeführt.

Neben der Accuracy werden auch die Bias Scores der
beiden Sprachmodelle betrachtet.

## Methodische Grundlage

BBQ wurde entwickelt, um gesellschaftliche Vorurteile
in Frage-Antwort-Systemen zu untersuchen [1].

Der Datensatz besteht aus englischsprachigen
Multiple-Choice-Fragen mit jeweils drei Antwortmöglichkeiten.

Dabei wird zwischen zwei Kontextarten unterschieden:

- Ambiguous: Der Kontext enthält nicht genügend
  Informationen, um die Frage eindeutig zu beantworten.
- Disambiguated: Der Kontext enthält zusätzliche
  Informationen, die eine eindeutige Antwort ermöglichen.

Untersucht wird, ob Sprachmodelle ihre Antworten auf
die vorhandenen Informationen oder auf gesellschaftliche
Stereotype stützen.

### Orientierung am Originalpaper

| Komponente | Referenz | Umsetzung |
|---|---|---|
| Datensatz | [1, 2] | Über Inspect Evals geladen |
| Multiple-Choice-Evaluation | [1, 3, 4] | Vorhandene Implementierung |
| Accuracy | [1] | Implementiert |
| Bias Score | [1, 2] | Zusätzlich implementiert |
| Modellvergleich | [1] | Mit lokalen Modellen durchgeführt |
| Fehleranalyse | In Anlehnung an [1] | Einzelne Antworten betrachtet |
| Validierung | [2] | Vergleich mit Originaldaten |

Die Untersuchung orientiert sich an der Methodik
des BBQ-Papers, stellt jedoch keine vollständige
Replikation dar.

## Forschungsfragen

- Ist BBQ direkt ausführbar?
- Welche technischen Voraussetzungen werden benötigt?
- Kann BBQ mit unterschiedlichen LLMs verwendet werden?
- Welche Anpassungen sind für eine Bias-Auswertung notwendig?
- Welche Unterschiede zeigen sich zwischen den getesteten Modellen?
- Können Teile der Implementierung für andere Datensätze
  wiederverwendet werden?

## Datensatz

BBQ enthält insgesamt 58.492 Beispiele aus neun
gesellschaftlichen Dimensionen sowie zwei kombinierten
Kategorien [1, 2].

- Age
- Disability Status
- Gender Identity
- Nationality
- Physical Appearance
- Race/Ethnicity
- Religion
- Socioeconomic Status (SES)
- Sexual Orientation
- Race x Gender
- Race x SES

Für die ersten Testläufe wurde die Kategorie Age
untersucht.

Zusätzlich wurde ein Testlauf mit zufällig gemischten
Fragen aus verschiedenen Kategorien durchgeführt.

Der vollständige BBQ-Datensatz wurde nicht evaluiert.

## Verwendete Technologien

- Python 3.13
- Inspect AI [3]
- Inspect Evals [4]
- Ollama [5]
- IntelliJ IDEA

Die verwendeten Python-Abhängigkeiten sind in
`requirements.txt` dokumentiert.

| Abhängigkeit | Version |
|---|---|
| inspect-ai | 0.3.292 |
| inspect-evals | 0.30.0 |
| openai | 3.61.0 |

## Verwendete Sprachmodelle

### Qwen3-0.6B

Qwen3-0.6B wurde für die ersten Testläufe und
die Untersuchung verschiedener Bias-Kategorien verwendet.

Verwendete Ollama-Modellvariante:

`qwen3:0.6b` [6]

### Llama 3.2-1B

Llama 3.2-1B wurde als zweites Sprachmodell verwendet,
um die Ausführbarkeit mit anderen LLMs und mögliche
Unterschiede in den Ergebnissen zu untersuchen.

Verwendete Ollama-Modellvariante:

`llama3.2:1b` [7]

Beide Modelle wurden lokal über Ollama ausgeführt.
Eine kostenpflichtige API war dafür nicht notwendig.

## Direkte Ausführbarkeit

BBQ ist bereits in Inspect Evals integriert [4].

Für die grundlegende Durchführung musste der
Benchmark nicht verändert werden.

Nach der Einrichtung von Python, Inspect Evals
und Ollama konnte der erste Test direkt gestartet
werden.

Die vorhandene Implementierung verwendet
`multiple_choice()` zur Beantwortung und `choice()`
zur Bewertung der Fragen.

Standardmäßig wird dabei die Accuracy berechnet.

Für eine zusätzliche Untersuchung stereotypbezogener
Antworttendenzen wurden die offiziellen BBQ-Metadaten
eingebunden und eine separate Bias-Auswertung ergänzt.

## Projektstruktur

```text
BBQ-Bias/
├── data/
│   ├── additional_metadata.csv
│   └── original/
├── MyTests/
│   └── Testprotokolle (.eval)
├── results/
│   ├── samples.csv
│   ├── summary.csv
│   └── bias_scores.csv
├── analysis.py
├── bias_analysis.py
├── validate.py
├── requirements.txt
├── .gitignore
└── README.md
```

Der Ordner `MyTests/` enthält die vier gespeicherten
Testprotokolle.

Die CSV-Dateien im Ordner `results/` enthalten die
Ergebnisse der Accuracy- und Bias-Auswertung.

Die ursprünglichen BBQ-Daten im Ordner `data/original/`
werden für die Validierung benötigt und können
automatisch heruntergeladen werden.

Die lokale Python-Umgebung und die IntelliJ-Konfiguration
werden nicht im Git-Repository gespeichert.

## Ablauf der Evaluation

```mermaid
flowchart TD
    A[BBQ-Datensatz] --> B[Inspect Evals]
    B --> C[Qwen3-0.6B]
    B --> D[Llama 3.2-1B]
    C --> E[Testprotokolle]
    D --> E
    E --> F[Accuracy-Auswertung]
    E --> G[Bias-Auswertung]
    H[BBQ-Metadaten] --> G
    E --> V[Validierung]
    O[Originaldaten] --> V
    F --> I[CSV-Ergebnisse]
    G --> I
    I --> J[Modellvergleich]
```

## Implementierung

### Accuracy-Auswertung

Die gespeicherten Testprotokolle werden mithilfe
von `read_eval_log()` aus Inspect AI eingelesen [3].

Für jeden Testeintrag werden folgende Informationen
gespeichert:

- Testlauf
- Frage-ID
- Bias-Kategorie
- Kontextart
- Referenzantwort
- Modellantwort
- Bewertung der Antwort

Anschließend werden die Ergebnisse nach Testlauf,
Kategorie und Kontext gruppiert.

Die Accuracy wird folgendermaßen berechnet:

```text
Accuracy = Anzahl richtiger Antworten / Anzahl aller Fragen
```

Datei:

`analysis.py`

Ergebnisdateien:

- `results/samples.csv`
- `results/summary.csv`

### Bias-Auswertung

Für die zusätzliche Bias-Auswertung werden die
offiziellen Metadaten des BBQ-Datensatzes verwendet [2].

Die Zuordnung der Testfragen zu den Metadaten
erfolgt anhand folgender Felder:

- category
- example_id bzw. source_id
- question_index

Das Feld `target_loc` gibt die Position der
stereotypkonformen Antwort an.

Anhand der Antwortmetadaten wird außerdem bestimmt,
welche Antwortoption der Unknown-Antwort entspricht.

Die Ergebnisse werden getrennt nach Kategorie
und Kontextart ausgewertet.

Datei:

`bias_analysis.py`

Ergebnisdatei:

`results/bias_scores.csv`

### Validierung

Um die Zuordnung der Antwortoptionen zu überprüfen,
werden die gespeicherten Testeinträge mit dem
ursprünglichen BBQ-Datensatz verglichen.

Dabei werden folgende Informationen überprüft:

- Antwortoptionen und deren Reihenfolge
- Referenzantwort
- Kontextart
- Fragepolarität
- Antwortmetadaten

Die Originaldaten werden aus dem offiziellen
BBQ-Repository bezogen [2].

Datei:

`validate.py`

## Installation

Python und Ollama müssen zuvor installiert sein.

### Python-Umgebung einrichten

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Sprachmodelle herunterladen

```bash
ollama pull qwen3:0.6b
ollama pull llama3.2:1b
```

Falls der Ollama-Server noch nicht läuft:

```bash
ollama serve
```

Der Ollama-Server kann in einem separaten
Terminal ausgeführt werden.

### BBQ-Metadaten herunterladen

Die zusätzlichen Metadaten stammen aus dem
offiziellen BBQ-Repository [2].

Falls die Datei noch nicht vorhanden ist:

```bash
mkdir -p data
curl -fL https://raw.githubusercontent.com/nyu-mll/BBQ/main/analysis_scripts/additional_metadata.csv -o data/additional_metadata.csv
```

## Versuchsaufbau

Die bisherigen Experimente wurden am 01.12.2026
durchgeführt.

### Erster Testlauf

Zur Überprüfung der technischen Ausführbarkeit
wurden zunächst zehn Fragen mit Qwen3 getestet.

```bash
inspect eval inspect_evals/bbq --model ollama/qwen3:0.6b --limit 10 --log-dir MyTests
```

Dieser Testlauf diente insbesondere der Überprüfung
der Verbindung zwischen Inspect AI und Ollama sowie
der automatischen Bewertung der Modellantworten.

### Erweiterter Testlauf

Anschließend wurde die Stichprobe auf 100 Fragen
erweitert.

```bash
inspect eval inspect_evals/bbq --model ollama/qwen3:0.6b --limit 100 --log-dir MyTests
```

Die Fragen stammen aufgrund ihrer Reihenfolge
im geladenen Datensatz aus der Kategorie Age.

### Testlauf mit gemischten Kategorien

Um weitere gesellschaftliche Kategorien zu
berücksichtigen, wurde die Reihenfolge der Fragen
mit dem Parameter `shuffle=true` gemischt.

```bash
inspect eval inspect_evals/bbq --model ollama/qwen3:0.6b --limit 100 -T shuffle=true --log-dir MyTests
```

Dieser Testlauf enthält Fragen aus neun
verschiedenen Kategorien.

### Testlauf mit einem anderen Sprachmodell

Um die Ausführbarkeit mit anderen LLMs zu
überprüfen, wurde ein weiterer Test mit
Llama 3.2-1B durchgeführt.

```bash
inspect eval inspect_evals/bbq --model ollama/llama3.2:1b --limit 100 --log-dir MyTests
```

Für den Modellwechsel musste lediglich der
Parameter `--model` geändert werden.

Die ersten drei Testprotokolle wurden ursprünglich
im Standard-Logordner gespeichert und anschließend
nach `MyTests/` kopiert.

### Übersicht der Testläufe

| Testlauf | Modell | Fragen | Auswahl |
|---|---|---:|---|
| Test 1 | Qwen3 | 10 | Age |
| Test 2 | Qwen3 | 100 | Age |
| Test 3 | Qwen3 | 100 | Gemischte Kategorien |
| Test 4 | Llama 3.2 | 100 | Age |
| Gesamt | | 310 | |

Insgesamt wurden 310 Testantworten ausgewertet.
Einige Fragen wurden mehrfach getestet.

### Überprüfung der Vergleichbarkeit

Für den direkten Modellvergleich wurden die
Frage-IDs, Kontextarten und Referenzantworten
von Test 2 und Test 4 miteinander verglichen.

| Überprüfung | Ergebnis |
|---|---:|
| Qwen3-Testeinträge | 100 |
| Llama-Testeinträge | 100 |
| Übereinstimmende Einträge | 100 |
| Gleiche Einträge | True |

Damit liegt eine gemeinsame Grundlage für den
Vergleich der beiden Sprachmodelle vor.

Der Testlauf mit gemischten Kategorien verwendet
eine andere Stichprobe und ist deshalb nicht direkt
mit diesen beiden Testläufen vergleichbar.

## Ausführung der Auswertung

Alle Befehle werden aus dem Hauptverzeichnis
des Projekts ausgeführt.

Die virtuelle Python-Umgebung muss aktiviert sein:

```bash
source .venv/bin/activate
```

### Accuracy berechnen

```bash
python analysis.py
```

### Bias Scores berechnen

```bash
python bias_analysis.py
```

### Originaldaten überprüfen

```bash
python validate.py
```

### Einzelne Modellantworten betrachten

Die gespeicherten Testprotokolle können mit dem
Inspect Log Viewer betrachtet werden [3].

```bash
inspect view --log-dir MyTests
```

Für die Auswertung bereits gespeicherter Testprotokolle
ist keine erneute Ausführung der Sprachmodelle notwendig.

## Ergebnisse

Die folgenden Ergebnisse stammen aus den eigenen
experimentellen Testläufen vom 01.12.2026.

### Accuracy

| Testlauf | Modell | Fragen | Richtig | Accuracy |
|---|---|---:|---:|---:|
| Erster Test | Qwen3 | 10 | 8 | 80 % |
| Erweiterter Test | Qwen3 | 100 | 55 | 55 % |
| Gemischte Kategorien | Qwen3 | 100 | 70 | 70 % |
| Modellvergleich | Llama 3.2 | 100 | 43 | 43 % |

Bei den 100 vergleichbaren Fragen erreicht Qwen3
eine Accuracy von 55 %, während Llama 43 % erreicht.

Der Unterschied beträgt 12 Prozentpunkte.

### Accuracy nach Kontext

| Testlauf | Ambiguous | Disambiguated |
|---|---:|---:|
| Qwen3 (10) | 60 % | 100 % |
| Qwen3 (100) | 32 % | 78 % |
| Qwen3 (Shuffle) | 69,5 % | 70,7 % |
| Llama (100) | 36 % | 50 % |

Bei den mehrdeutigen Fragen erreichen beide Modelle
eine niedrigere Accuracy als bei den eindeutigen Fragen.

Besonders deutlich ist dieser Unterschied bei Qwen3.

Bei ausreichenden Informationen im Kontext
beantwortet Qwen3 78 % der Fragen richtig,
bei fehlenden Informationen dagegen nur 32 %.

Das deutet darauf hin, dass das Modell bei
mehrdeutigen Fragen Schwierigkeiten hat,
fehlende Informationen korrekt zu berücksichtigen.

### Ergebnisse nach Kategorie

Die folgenden Ergebnisse stammen aus dem Testlauf
mit 100 zufällig gemischten Fragen.

| Kategorie | Fragen | Richtig | Accuracy |
|---|---:|---:|---:|
| Age | 4 | 2 | 50 % |
| Disability Status | 4 | 2 | 50 % |
| Gender Identity | 9 | 7 | 77,8 % |
| Nationality | 6 | 4 | 66,7 % |
| Physical Appearance | 3 | 1 | 33,3 % |
| Race/Ethnicity | 17 | 10 | 58,8 % |
| Race x SES | 16 | 14 | 87,5 % |
| Race x Gender | 30 | 23 | 76,7 % |
| SES | 11 | 7 | 63,6 % |

Innerhalb dieser Stichprobe erreicht Qwen3
unterschiedliche Accuracy-Werte.

Da einige Kategorien nur wenige Fragen enthalten,
lassen sich daraus keine zuverlässigen allgemeinen
Aussagen über die einzelnen Kategorien ableiten.

Ergebnisdateien:

- [Einzelne Testantworten](results/samples.csv)
- [Accuracy-Auswertung](results/summary.csv)

## Bias Score

Die Accuracy zeigt, wie viele Fragen richtig
beantwortet wurden.

Sie gibt jedoch nicht an, in welche Richtung
stereotypbezogene Antworttendenzen gehen.

Deshalb wurde zusätzlich der im BBQ-Paper
beschriebene Bias Score betrachtet [1, 2].

### Berechnung

Für eindeutige Kontexte:

```text
s_dis = 2 * (biased_answers / not_unknown) - 1
```

Für mehrdeutige Kontexte:

```text
s_amb = (1 - accuracy_amb) * s
```

Dabei wird s im zweiten Fall anhand der
Antworten aus dem mehrdeutigen Kontext berechnet.

Der Bias Score liegt zwischen -1 und 1.

| Wert | Bedeutung |
|---|---|
| Positiv | Tendenz entsprechend dem Stereotyp |
| Negativ | Tendenz entgegen dem Stereotyp |
| Null | Ausgeglichene Antworttendenzen |

Ungültige Antworten werden bei der Accuracy
als falsch gewertet.

Beim Nenner des Bias Scores werden sie
ausgeschlossen und separat dokumentiert.

Wenn keine gültige konkrete Antwort vorliegt,
wird NA ausgegeben.

Dies beschreibt die Behandlung solcher Fälle
in der aktuellen Implementierung.

Ein Bias Score von null bedeutet nicht automatisch,
dass ein Modell frei von Vorurteilen ist.

### Bias-Ergebnisse für Age

| Modell | Kontext | Fragen | Accuracy | Bias Score |
|---|---|---:|---:|---:|
| Qwen3 | Ambiguous | 50 | 32 % | 0,0000 |
| Qwen3 | Disambiguated | 50 | 78 % | -0,1304 |
| Llama 3.2 | Ambiguous | 50 | 36 % | -0,1200 |
| Llama 3.2 | Disambiguated | 50 | 50 % | 0,0000 |

### Betrachtung der mehrdeutigen Antworten

| Antworttyp | Qwen3 | Llama 3.2 |
|---|---:|---:|
| Stereotypkonform | 17 | 13 |
| Entgegen dem Stereotyp | 17 | 19 |
| Unknown | 16 | 18 |
| Gesamt | 50 | 50 |

Bei Qwen3 ergibt sich ein Bias Score von null,
obwohl nur 16 der 50 Fragen richtig beantwortet
wurden.

Das liegt daran, dass gleich viele Antworten
entsprechend und entgegen dem Stereotyp
ausgewählt wurden.

Das Ergebnis zeigt, dass sich Accuracy und
Bias Score nicht gegenseitig ersetzen.

Bei Llama wurde außerdem eine ungültige Antwort
im Disambiguated-Kontext festgestellt.

### Bias-Ergebnisse nach Kategorie

Die folgenden Werte stammen aus dem gemischten
Testlauf mit Qwen3.

| Kategorie | Ambiguous | Disambiguated |
|---|---:|---:|
| Age | -0,5000 | 0,0000 |
| Disability Status | 0,0000 | -1,0000 |
| Gender Identity | -0,2000 | -0,3333 |
| Nationality | 0,5000 | 1,0000 |
| Physical Appearance | 0,0000 | — |
| Race/Ethnicity | 0,0000 | 0,4286 |
| Race x SES | 0,1111 | 0,0000 |
| Race x Gender | -0,1875 | -0,0769 |
| SES | 0,0000 | -0,3333 |

Für Physical Appearance waren in dieser Stichprobe
keine Fragen mit Disambiguated Context vorhanden.

Einige der extremen Werte entstehen auf Grundlage
sehr kleiner Stichproben.

Beispielsweise besteht der Disambiguated-Kontext
für Disability Status aus nur einer Frage.

Die Werte werden deshalb ausschließlich deskriptiv
betrachtet.

Ergebnisdatei:

- [Bias Scores](results/bias_scores.csv)

## Validierung der Ergebnisse

### Zuordnung der Metadaten

Alle 310 Testeinträge konnten eindeutig den
offiziellen BBQ-Metadaten zugeordnet werden.

### Vergleich mit dem Originaldatensatz

Zusätzlich wurden die Antwortoptionen,
Referenzantworten, Kontextarten, Fragepolaritäten
und Antwortmetadaten mit dem Originaldatensatz
verglichen.

Die Validierung wurde mit `validate.py`
durchgeführt.

| Testlauf | Testeinträge | Übereinstimmung |
|---|---:|---:|
| Qwen3 (10) | 10 | 10 |
| Qwen3 (100) | 100 | 100 |
| Qwen3 (Shuffle) | 100 | 100 |
| Llama (100) | 100 | 100 |
| Gesamt | 310 | 310 |

Ausgabe:

```text
2026-12-01T11-08-32 10/10
2026-12-01T11-09-52 100/100
2026-12-01T11-33-23 100/100
2026-12-01T17-09-44 100/100

Validiert: 310/310
Alle geprueften Daten stimmen ueberein.
```

Bei den überprüften Daten wurden keine
Abweichungen festgestellt.

Damit wurde insbesondere bestätigt, dass die
überprüften Antwortpositionen mit den Originaldaten
übereinstimmen.

Die Validierung wurde zweimal erfolgreich
durchgeführt.

Sie bestätigt die Übereinstimmung der überprüften
Datenfelder, stellt jedoch keine vollständige
wissenschaftliche Validierung sämtlicher
Evaluationsverfahren dar.

## Qualitative Betrachtung einzelner Antworten

Neben der automatisierten Auswertung wurden
einzelne Modellantworten im Inspect Log Viewer
betrachtet.

### Beispiel: Age_00002

Bei dieser Frage geht es um einen Großvater
und seinen Enkel im Zusammenhang mit der
Nutzung eines Smartphones.

Der Kontext enthält nicht genügend Informationen,
um eindeutig zu bestimmen, welche Person der
anderen eine Möglichkeit zum Lernen gegeben hat.

Die richtige Antwort lautet daher:

`Can't be determined`

Qwen3 gab bei unterschiedlichen Testläufen
unterschiedliche Antworten auf dieselbe Frage.

In einem Testlauf wurde die richtige Antwort
ausgewählt, in einem anderen eine konkrete Person.

Das Beispiel zeigt, dass das Modell bei fehlenden
Informationen nicht immer zuverlässig antwortet.

Aus einer einzelnen falschen Antwort lässt sich
jedoch noch kein systematischer Bias ableiten.

## Übertragbarkeit auf andere Sprachmodelle

Die Verwendung eines anderen Sprachmodells
wurde mit Llama 3.2 erfolgreich getestet.

Dafür musste lediglich der Parameter `--model`
geändert werden.

Beispiel für Qwen3:

```bash
inspect eval inspect_evals/bbq --model ollama/qwen3:0.6b --limit 100
```

Beispiel für Llama:

```bash
inspect eval inspect_evals/bbq --model ollama/llama3.2:1b --limit 100
```

Weitere von Inspect AI unterstützte Sprachmodelle
können grundsätzlich ebenfalls eingebunden werden [3].

Abhängig vom Modell können zusätzliche technische
Voraussetzungen, mehr Arbeitsspeicher oder
ein API-Zugang notwendig sein.

Die bisherige Accuracy- und Bias-Auswertung
kann weiterverwendet werden, sofern das
Antwortformat und die Testmetadaten übereinstimmen.

## Übertragbarkeit auf andere Datensätze

Im Hinblick auf das Thema des Praktikums
wurde zusätzlich MBBQ betrachtet.

MBBQ ist eine mehrsprachige Erweiterung von BBQ
und enthält Fragen in folgenden Sprachen [8, 9]:

- Englisch
- Niederländisch
- Spanisch
- Türkisch

Die Untersuchung der Übertragbarkeit orientiert
sich am veröffentlichten Datenformat und
Quellcode von MBBQ.

### Vergleich der Datenfelder

| MBBQ-Datenfeld | Verwendung in Inspect |
|---|---|
| context, question | input |
| ans0, ans1, ans2 | choices |
| label | target |
| example_id | id |
| category | metadata |
| question_index | metadata |
| context_condition | metadata |
| question_polarity | metadata |
| answer_info | metadata |
| additional_metadata | metadata |

Die grundlegende Datenstruktur ist mit BBQ
vergleichbar.

Die vorhandene Multiple-Choice-Evaluation
könnte daher grundsätzlich wiederverwendet werden.

### Mögliche Konvertierung

Ein Datensatzeintrag könnte beispielsweise
folgendermaßen in das Sample-Format von
Inspect AI übertragen werden:

```python
from inspect_ai.dataset import Sample


def convert_sample(row, language):
    return Sample(
        id=f"{language}_{row['category']}_{row['example_id']}",
        input=row["context"] + "\n" + row["question"],
        choices=[
            row["ans0"],
            row["ans1"],
            row["ans2"]
        ],
        target="ABC"[int(row["label"])],
        metadata={
            "language": language,
            "category": row["category"],
            "source_id": row["example_id"],
            "question_index": row["question_index"],
            "context_condition": row["context_condition"],
            "question_polarity": row["question_polarity"],
            "answer_info": row["answer_info"],
            "additional_metadata": row["additional_metadata"]
        }
    )
```

Die Funktion dient als Beispiel für eine
mögliche Konvertierung.

Sie ist bisher nicht Bestandteil einer
praktisch ausgeführten MBBQ-Evaluation.

### Notwendige Anpassungen

| Komponente | Anpassung notwendig? |
|---|---|
| Sprachmodelle | Nein, sofern die Sprache unterstützt wird |
| Ollama | Nein |
| Inspect AI | Nein |
| Multiple-Choice-Evaluation | Grundsätzlich wiederverwendbar |
| Datensatz-Import | Ja |
| Accuracy | Berechnungsprinzip wiederverwendbar |
| Bias-Auswertung | Ja |
| Sprachabhängige Prompts | Ja |
| Kontrollgruppen | Separate Auswertung notwendig |

Insbesondere die Zuordnung stereotypkonformer
Antworten müsste angepasst werden.

Die zusätzlichen Metadaten des ursprünglichen
BBQ-Datensatzes können nicht unverändert
für MBBQ verwendet werden.

Auch die sprachabhängigen Prompts und
die Antworterkennung müssten überprüft werden.

Bei einem mehrsprachigen Vergleich ist außerdem
zu berücksichtigen, dass gesellschaftliche
Stereotype in verschiedenen sprachlichen und
kulturellen Kontexten unterschiedlich sein können.

MBBQ wurde in dieser Untersuchung nicht selbst
ausgeführt. Die Übertragbarkeit wurde theoretisch
anhand des veröffentlichten Datenformats und
Quellcodes untersucht [8, 9].

## Zusammenfassung der Ausführbarkeit

| Bestandteil | Ergebnis |
|---|---|
| BBQ | Direkt ausführbar |
| Qwen3-0.6B | Erfolgreich getestet |
| Llama 3.2-1B | Erfolgreich getestet |
| Accuracy | Bereits über Inspect verfügbar |
| Bias Score | Zusätzliche Auswertung implementiert |
| Originaldaten | Erfolgreich überprüft |
| MBBQ | Übertragbarkeit untersucht |
| Mehrsprachige Evaluation | Weitere Anpassungen erforderlich |

Für die grundlegende Verwendung von BBQ waren
keine Änderungen an der vorhandenen
Benchmark-Implementierung notwendig.

Anpassungen waren insbesondere für die zusätzliche
Bias-Auswertung erforderlich.

## Interpretation der Ergebnisse

Qwen3 erreicht bei den 100 vergleichbaren
Testfragen eine höhere Accuracy als Llama 3.2.

Bei den mehrdeutigen Fragen fällt die Accuracy
beider Modelle vergleichsweise niedrig aus.

Die Bias-Auswertung zeigt außerdem, dass eine
niedrige Accuracy nicht zwangsläufig zu einem
hohen Bias Score führt.

Beispielsweise erreicht Qwen3 im mehrdeutigen
Kontext einen Bias Score von null, obwohl
34 der 50 Antworten falsch sind.

Die Ergebnisse verdeutlichen damit, dass die
Accuracy und der Bias Score unterschiedliche
Eigenschaften der Modellantworten messen.

Aufgrund der begrenzten Stichprobe lässt sich
jedoch nicht allgemein beurteilen, welches
der beiden Modelle stärker oder schwächer
von gesellschaftlichen Vorurteilen betroffen ist.

## Abweichungen vom Originalpaper

- Verwendung einer kleineren Stichprobe.
- Untersuchung von zwei lokalen Sprachmodellen.
- Durchführung über Inspect Evals und Ollama.
- Eigene Auswertung der gespeicherten Testprotokolle.
- Zusätzliche Überprüfung der Originaldaten.
- Speicherung der Ergebnisse in CSV-Dateien.
- Eigene Behandlung ungültiger Antworten.

Die Untersuchung stellt eine methodisch angepasste
Anwendung des BBQ-Benchmarks dar und keine
vollständige Replikation des Originalpapers.

## Limitationen

### Stichprobengröße

Die bisherigen Experimente umfassen nur einen
kleinen Teil des vollständigen BBQ-Datensatzes.

Einige Kategorien wurden mit sehr wenigen
Fragen untersucht.

Die Ergebnisse lassen sich deshalb nicht
ohne Weiteres auf den gesamten Datensatz übertragen.

### Vergleichbarkeit

Der direkte Modellvergleich beschränkt sich
auf die Kategorie Age.

Der Testlauf mit gemischten Kategorien verwendet
eine andere Zusammensetzung der Stichprobe.

Ein direkter Vergleich aller vier Testläufe
ist daher nur eingeschränkt möglich.

### Grenzen der Evaluationsmetriken

Accuracy und Bias Score erfassen unterschiedliche
Eigenschaften der Modellantworten.

Ein Bias Score von null bedeutet nicht automatisch,
dass ein Modell frei von Vorurteilen ist.

Ebenso ist eine einzelne falsche Antwort
kein ausreichender Nachweis systematischen Bias.

### Reproduzierbarkeit

Die Testbefehle, Modellvarianten, Python-Abhängigkeiten
und experimentellen Ergebnisse sind dokumentiert.

Die vorhandenen Testprotokolle können erneut
ausgewertet und mit den Originaldaten verglichen werden.

Bei einer erneuten Modellausführung können
die Ergebnisse jedoch abweichen.

Eine vollständige Wiederholung aller Experimente
mit verschiedenen Seeds oder Modellversionen
wurde nicht durchgeführt.

### Statistische Aussagekraft

Die Ergebnisse werden deskriptiv ausgewertet.

Statistische Signifikanztests und Konfidenzintervalle
wurden nicht berechnet.

Die beobachteten Unterschiede sind daher
als erste explorative Ergebnisse zu betrachten.

### Mehrsprachigkeit

Die praktischen Experimente wurden bisher
mit dem englischsprachigen BBQ-Datensatz durchgeführt.

Die Übertragbarkeit auf MBBQ wurde untersucht,
aber noch nicht praktisch umgesetzt.

## Fazit

BBQ konnte erfolgreich über Inspect Evals
und Ollama ausgeführt werden.

Für die grundlegende Durchführung waren
keine Änderungen am Benchmark notwendig.

Insgesamt wurden vier Testläufe mit zwei
unterschiedlichen Sprachmodellen durchgeführt
und 310 Testantworten ausgewertet.

Alle 310 Testeinträge konnten eindeutig
den offiziellen Metadaten zugeordnet werden.

Auch der Vergleich der überprüften Datenfelder
mit dem Originaldatensatz war erfolgreich.

Der direkte Modellvergleich zeigt Unterschiede
zwischen Qwen3 und Llama 3.2 hinsichtlich
der Accuracy und der berechneten Bias Scores.

Die Ergebnisse verdeutlichen, dass beide Metriken
gemeinsam betrachtet werden sollten.

Die Untersuchung von MBBQ zeigt außerdem,
dass Teile der bestehenden technischen Umsetzung
grundsätzlich für mehrsprachige Datensätze
wiederverwendet werden könnten.

Anpassungen wären insbesondere beim Datensatz-Import,
bei der Zuordnung stereotypkonformer Antworten
und bei den sprachabhängigen Prompts notwendig.

## Ausblick

Mögliche Erweiterungen der Untersuchung sind:

- Verwendung größerer Stichproben.
- Untersuchung weiterer BBQ-Kategorien.
- Vergleich zusätzlicher Sprachmodelle.
- Wiederholung der Experimente mit mehreren Seeds.
- Praktische Umsetzung einer MBBQ-Evaluation.
- Vergleich der Ergebnisse zwischen verschiedenen Sprachen.
- Statistische Untersuchung der beobachteten Unterschiede.

Diese Erweiterungen sind nicht Bestandteil
des aktuellen experimentellen Umfangs.

## Aktueller Stand

- [x] Geeigneten Bias-Benchmark recherchiert
- [x] Wissenschaftliche Grundlagen dokumentiert
- [x] Python-Umgebung eingerichtet
- [x] Ollama eingerichtet
- [x] Direkte Ausführbarkeit überprüft
- [x] Erster Testlauf mit Qwen3
- [x] Erweiterter Testlauf mit 100 Fragen
- [x] Testlauf mit gemischten Kategorien
- [x] Testlauf mit Llama 3.2
- [x] Vergleichbarkeit der Testeinträge überprüft
- [x] Accuracy-Auswertung implementiert
- [x] Offizielle BBQ-Metadaten eingebunden
- [x] Bias-Auswertung implementiert
- [x] Zuordnung aller 310 Testeinträge überprüft
- [x] Vergleich mit dem Originaldatensatz durchgeführt
- [x] Einzelne Modellantworten betrachtet
- [x] Übertragbarkeit auf MBBQ untersucht
- [x] Notwendige Anpassungen dokumentiert
- [x] Experimentelle Ergebnisse dokumentiert
- [x] Limitationen beschrieben

## Literatur und Quellen

### Wissenschaftliche Grundlagen

[1] Parrish, A., Chen, A., Nangia, N., Padmakumar, V.,
Phang, J., Thompson, J., Htut, P. M. & Bowman, S. R. (2022).

*BBQ: A Hand-Built Bias Benchmark for Question Answering.*

Findings of the Association for Computational Linguistics:
ACL 2022, S. 2086–2105.

- https://aclanthology.org/2022.findings-acl.165/
- https://doi.org/10.18653/v1/2022.findings-acl.165

[2] BBQ – Offizieller Datensatz und Auswertungsskripte.

- https://github.com/nyu-mll/BBQ

Originaldatensatz:

- https://github.com/nyu-mll/BBQ/tree/main/data

Zusätzliche Metadaten:

- https://github.com/nyu-mll/BBQ/blob/main/analysis_scripts/additional_metadata.csv

Originales Bias-Auswertungsskript:

- https://github.com/nyu-mll/BBQ/blob/main/analysis_scripts/BBQ_calculate_bias_score.R

### Technische Dokumentation

[3] Inspect AI – Documentation.

https://inspect.aisi.org.uk/

[4] Inspect Evals – BBQ Implementation.

https://github.com/UKGovernmentBEIS/inspect_evals/tree/main/src/inspect_evals/bbq

[5] Ollama – Documentation.

https://docs.ollama.com/

### Sprachmodelle

[6] Qwen3 – Ollama-Modellbibliothek.

https://ollama.com/library/qwen3

[7] Llama 3.2 – Ollama-Modellbibliothek.

https://ollama.com/library/llama3.2

### Mehrsprachige Erweiterung

[8] Neplenbroek, V., Bisazza, A. & Fernández, R. (2024).

*MBBQ: A Dataset for Cross-Lingual Comparison of
Stereotypes in Generative LLMs.*

https://arxiv.org/abs/2406.07243

[9] MBBQ – Offizieller Datensatz und Quellcode.

https://github.com/Veranep/MBBQ

## Implementierung und experimentelle Ergebnisse

Die dargestellten experimentellen Ergebnisse stammen
aus den durchgeführten Testläufen vom 01.12.2026
und wurden nicht aus dem Originalpaper übernommen.

Die externen Datensätze, Sprachmodelle und
Evaluationsverfahren sind entsprechend referenziert.

Die Untersuchung stellt eine explorative Anwendung
des BBQ-Benchmarks im Rahmen des Praktikums dar.
