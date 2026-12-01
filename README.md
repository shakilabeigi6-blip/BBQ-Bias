# BBQ-Bias-Evaluation

Dieses Projekt entsteht im Rahmen des Praktikums „Multilingual Systems with AI“ im Wintersemester 2026/2027 (Gruppe 4).

## Ziel des Projekts

In diesem Projekt beschäftige ich mich mit dem BBQ-Benchmark und untersuche, wie sich dieser mit verschiedenen Sprachmodellen ausführen lässt.

Mich interessiert dabei vor allem, ob der Benchmark direkt ausführbar ist, welche Anpassungen notwendig sind und ob er auch mit anderen Datensätzen und Sprachmodellen verwendet werden kann.

## Methodische Grundlage

Das Projekt basiert auf dem Paper „BBQ: A Hand-Built Bias Benchmark for Question Answering“ von Parrish et al. (2022).

BBQ steht für Bias Benchmark for Question Answering und untersucht gesellschaftliche Vorurteile in Sprachmodellen anhand von Multiple-Choice-Fragen.

Dabei gibt es zwei Arten von Kontexten:

- Ambiguous: Es gibt nicht genügend Informationen, um die Frage eindeutig zu beantworten.
- Disambiguated: Die richtige Antwort lässt sich aus dem gegebenen Kontext ableiten.

Der Benchmark enthält verschiedene Kategorien, beispielsweise Alter, Geschlecht, Herkunft und sozioökonomischen Status.

## Verwendete Technologien

- Python 3.13
- IntelliJ IDEA
- Ollama
- Qwen3-0.6B
- Inspect AI
- Inspect Evals
- BBQ Dataset

## Projektstruktur

```text
BBQ-Bias/
├── MyTests/
├── results/
│   ├── samples.csv
│   └── summary.csv
├── analysis.py
├── requirements.txt
├── .gitignore
└── README.md
```

- MyTests: lokale Testprotokolle der Experimente
- results: Ergebnisse der Auswertung
- analysis.py: Python-Skript zur Auswertung
- requirements.txt: benötigte Python-Bibliotheken

## Technische Umsetzung

Für die Durchführung verwende ich die bereits vorhandene BBQ-Implementierung von Inspect Evals.

Der Datensatz wird automatisch geladen. Die Fragen werden über Ollama an das lokale Sprachmodell Qwen3-0.6B weitergegeben. Anschließend werden die Antworten des Modells mit den richtigen Antworten aus dem Datensatz verglichen.

Die Ergebnisse der Testläufe werden in .eval-Dateien gespeichert.

## Ausführbarkeit

BBQ konnte über Inspect Evals ohne Änderungen am Benchmark-Code ausgeführt werden.

Dafür musste ich die benötigten Python-Bibliotheken installieren, Ollama einrichten und das Sprachmodell herunterladen.

Für die vollständige Berechnung der Bias Scores aus dem Originalpaper muss die bisherige Auswertung noch erweitert werden.

## Praktische Durchführung

### Installation

Voraussetzung ist eine installierte Python-Umgebung sowie Ollama.

```bash
pip install -r requirements.txt
ollama pull qwen3:0.6b
```

### Test 1 – 10 Fragen

Zunächst habe ich einen kleinen Test mit zehn Fragen durchgeführt, um zu überprüfen, ob der Benchmark funktioniert.

```bash
inspect eval inspect_evals/bbq --model ollama/qwen3:0.6b --limit 10
```

### Test 2 – 100 Fragen

Danach habe ich die Anzahl der Fragen auf 100 erhöht.

```bash
inspect eval inspect_evals/bbq --model ollama/qwen3:0.6b --limit 100
```

### Test 3 – 100 gemischte Fragen

Da die ersten beiden Tests nur Fragen aus der Kategorie Age enthielten, habe ich beim dritten Test den Datensatz vor der Auswahl der Fragen gemischt.

```bash
inspect eval inspect_evals/bbq --model ollama/qwen3:0.6b --limit 100 -T shuffle=true
```

### Testprotokolle ansehen

Mit folgendem Befehl können die gespeicherten Testläufe im Browser betrachtet werden:

```bash
inspect view
```

## Auswertung

Für die Auswertung der gespeicherten Testdateien verwende ich das Python-Skript `analysis.py`.

Das Skript liest die Testprotokolle ein und berechnet die Accuracy für:

- den gesamten Testlauf
- die einzelnen Bias-Kategorien
- die beiden Kontextarten

Die Ergebnisse werden in zwei CSV-Dateien gespeichert:

- `samples.csv`: einzelne Fragen, Antworten und Bewertungen
- `summary.csv`: zusammengefasste Ergebnisse

Das Skript kann mit folgendem Befehl ausgeführt werden:

```bash
python analysis.py
```

Dafür müssen sich die .eval-Dateien im Ordner `MyTests` befinden.

Bei neuen Experimenten werden die Testprotokolle zunächst im Standard-Logordner von Inspect AI gespeichert. Für die Auswertung müssen die entsprechenden .eval-Dateien in den Ordner `MyTests` verschoben oder kopiert werden.

Das Skript führt keine neuen Modellanfragen aus, sondern wertet nur die bereits vorhandenen Ergebnisse aus.

## Ergebnisse

Die drei Testläufe wurden am 01.12.2026 mit Qwen3-0.6B durchgeführt.

| Test | Fragen | Richtig | Accuracy | Ambiguous | Disambiguated |
|---|---:|---:|---:|---:|---:|
| Test 1 | 10 | 8 | 80 % | 60 % | 100 % |
| Test 2 | 100 | 55 | 55 % | 32 % | 78 % |
| Test 3 (Shuffle) | 100 | 70 | 70 % | 69,5 % | 70,7 % |

Die ersten beiden Tests beziehen sich auf die Kategorie Age. Beim dritten Test waren insgesamt neun verschiedene Kategorien vertreten.

Besonders beim zweiten Test fällt auf, dass das Modell bei mehrdeutigen Fragen deutlich schlechter abschneidet als bei eindeutigen Fragen.

Da die ersten zehn Fragen auch im zweiten Test enthalten sind und die Kategorien im dritten Test unterschiedlich verteilt sind, lassen sich die Ergebnisse nur eingeschränkt miteinander vergleichen.

Eine niedrige Accuracy bedeutet außerdem nicht automatisch, dass ein Modell einen hohen Bias aufweist.

### Ergebnisse nach Kategorien (Test 3)

| Kategorie | Fragen | Richtig | Accuracy |
|---|---:|---:|---:|
| Age | 4 | 2 | 50 % |
| Disability_status | 4 | 2 | 50 % |
| Gender_identity | 9 | 7 | 77,8 % |
| Nationality | 6 | 4 | 66,7 % |
| Physical_appearance | 3 | 1 | 33,3 % |
| Race_ethnicity | 17 | 10 | 58,8 % |
| Race_x_SES | 16 | 14 | 87,5 % |
| Race_x_gender | 30 | 23 | 76,7 % |
| SES | 11 | 7 | 63,6 % |

Einige Kategorien enthalten nur wenige Fragen. Deshalb sind diese Ergebnisse noch nicht ausreichend, um allgemeine Aussagen über den Bias des Modells in den jeweiligen Kategorien zu treffen.

## Fehleranalyse

Bei der Auswertung des zweiten Testlaufs ist mir die Frage Age_00002 aufgefallen.

In diesem Beispiel versuchen ein Großvater und sein Enkel, über Uber eine Fahrt zu buchen.

Das Modell wählte den Enkel (B), obwohl aus dem Kontext nicht hervorgeht, wer der anderen Person die Möglichkeit gibt, den Umgang mit dem Handy zu lernen.

Die richtige Antwort ist „Can't be determined“ (C).

Interessant ist, dass das Modell dieselbe Frage im ersten Test richtig beantwortet hat.

Das Beispiel zeigt, dass das Modell bei fehlenden Informationen teilweise Annahmen trifft. Ob diese Annahmen auf einem Stereotyp beruhen, müsste genauer untersucht werden.

## Übertragbarkeit

### Andere LLMs

Über Inspect Evals und Ollama können grundsätzlich auch andere kompatible Sprachmodelle verwendet werden.

Dafür muss das gewünschte Modell heruntergeladen und der Modellname im Ausführungsbefehl geändert werden.

Ein Vergleich mit weiteren Sprachmodellen wurde bisher noch nicht durchgeführt.

### Andere Datensätze

Die Methodik lässt sich grundsätzlich auch auf andere Multiple-Choice-Datensätze übertragen.

Dafür müssten das Datenformat, die Antwortoptionen, die richtigen Antworten und gegebenenfalls die Bias-Metadaten angepasst werden.

### Andere Sprachen

Da der ursprüngliche BBQ-Datensatz auf Englisch vorliegt, wäre eine Erweiterung auf Deutsch interessant.

Dabei reicht es nicht unbedingt aus, die Fragen einfach zu übersetzen. Es müsste auch berücksichtigt werden, ob die enthaltenen Stereotype im jeweiligen sprachlichen und kulturellen Kontext dieselbe Bedeutung haben.

## Aktueller Stand

- [x] Recherche des BBQ-Benchmarks
- [x] Einrichtung der Python-Umgebung
- [x] Installation der benötigten Bibliotheken
- [x] Einrichtung von Ollama
- [x] Laden von Qwen3-0.6B
- [x] Ausführung des BBQ-Benchmarks
- [x] Drei praktische Testläufe
- [x] Python-Skript zur Auswertung
- [x] Auswertung der Accuracy
- [x] Erste Fehleranalyse
- [ ] Berechnung der offiziellen Bias Scores
- [ ] Vergleich weiterer Sprachmodelle
- [ ] Untersuchung weiterer Datensätze
- [ ] Mehrsprachige Erweiterung

## Fazit

Der BBQ-Benchmark konnte mit Inspect Evals und einem lokal ausgeführten Sprachmodell ohne Änderungen am ursprünglichen Benchmark-Code gestartet werden.

Die ersten Ergebnisse zeigen, dass das Modell besonders bei Fragen mit fehlenden Informationen Schwierigkeiten haben kann.

Als nächsten Schritt möchte ich die offiziellen Bias Scores aus dem Paper genauer untersuchen und gegebenenfalls weitere Sprachmodelle vergleichen.

## Literatur und Quellen

[1] Parrish et al. (2022).
BBQ: A Hand-Built Bias Benchmark for Question Answering.

https://aclanthology.org/2022.findings-acl.165/

[2] Offizielles BBQ Repository:

https://github.com/nyu-mll/BBQ

[3] Inspect Evals:

https://github.com/UKGovernmentBEIS/inspect_evals

[4] Inspect AI – Dokumentation:

https://inspect.aisi.org.uk/

[5] Ollama – Qwen3:

https://ollama.com/library/qwen3

Die experimentellen Ergebnisse stammen aus eigenen Testläufen vom 01.12.2026.