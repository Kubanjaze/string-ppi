# Phase 84 — STRING PPI Network (v1.1)

## Goal
Query the STRING database API for KRAS protein-protein interactions, retrieve the top interaction partners, and produce a bar chart of combined scores.

## CLI
```bash
PYTHONUTF8=1 python main.py --protein KRAS --species 9606 --limit 10
```

## Outputs
- `output/ppi_network.csv` — tabular interaction data (43 rows)
- `output/ppi_barchart.png` — horizontal bar chart of partners by combined_score
- Console summary of top interactions

## Logic
1. Query STRING API: `https://string-db.org/api/json/network?identifiers={protein}&species={species}&limit={limit}`
2. Parse JSON response into DataFrame
3. Extract partner protein names (preferredName_B) and score
4. Sort by score descending, save CSV and bar chart

## Key Concepts
- REST API consumption with requests
- STRING database protein interaction scores
- matplotlib horizontal bar chart visualization

## Verification Checklist
- [x] `--help` works
- [x] API query returns valid JSON (43 interaction rows for KRAS)
- [x] CSV saved with correct columns
- [x] Bar chart saved as PNG
- [x] Console prints top interactions

## Results
- KRAS top partners: SOS1, RAF1, RALGDS, BRAF (all score 0.999)
- 43 total interaction rows returned (multiple evidence channels per partner)
- PIK3CA also prominent at 0.998

## Deviations
- STRING returns multiple rows per partner pair (different evidence channels), so 43 rows instead of 10
- Score column is named `score` not `combined_score` in the API response

## Risks
- STRING API may rate-limit or be temporarily unavailable
- Protein identifier may not resolve (handled gracefully with empty check)
