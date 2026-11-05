# Codebook: `data/seedling_counts.csv`

| Column | Type | Description |
| ------ | ---- | ----------- |
| `plot_id` | text | Plot identifier, `P01` to `P06` |
| `survey_date` | date | Date of the count, ISO 8601 (`YYYY-MM-DD`) |
| `species` | text | Common name of the tree species |
| `seedling_count` | integer | Seedlings under 30 cm tall counted in the plot |
| `observer` | text | Initials of the person who made the count |

Each plot is a 2 m by 2 m quadrat. Each plot was counted once.

## Count values

| Value | Meaning |
| ----- | ------- |
| Positive integer | Number of seedlings observed |
| `0` | Plot surveyed; no seedlings of this species observed |
| Empty | No valid count was obtained; never read as zero |

## Summary measure

`analysis/summarize.py` reports the mean per surveyed plot: every surveyed
plot is in the denominator, including plots with a count of `0`. Empty counts
are left out.

Earlier versions reported the mean per occupied plot, counting only plots with
a count above `0`. The June 2026 field report (`reports/june-report.md`, tag
`june-report`) uses that measure.
