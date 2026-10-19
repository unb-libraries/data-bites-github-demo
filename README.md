# Seedling Survey Demo

A small example research project used in the UNB Libraries workshop
**GitHub Basics for Researchers** (Data Bites! Research Data Management
Essentials, 2026-12-01).

The data are synthetic. They were written for teaching and describe no real
field survey.

## Research question

How many tree seedlings were counted per species across six forest plots in
June 2026?

## Contents

| Path | Description |
| ---- | ----------- |
| `data/seedling_counts.csv` | One row per plot, survey date and species |
| `docs/codebook.md` | Definition of every column and count value in the data file |
| `analysis/summarize.py` | Script that prints the mean seedling count per species |
| `reports/june-report.md` | The June 2026 field report, kept as issued |
| `CITATION.cff` | Citation metadata that GitHub shows as "Cite this repository" |
| `LICENSE` | Reuse terms |

## Reproduce the summary

Requires Python 3.9 or later. The script uses only the standard library.

```sh
python3 analysis/summarize.py
```

## Contact

UNB Libraries Research Data Management: <https://lib.unb.ca/rdm>
