# Phase 84 — STRING PPI Network (v1.0)

## Goal
Query the STRING database API for KRAS protein-protein interactions, retrieve the top interaction partners, and produce a bar chart of combined scores.

## CLI
```bash
PYTHONUTF8=1 python main.py --protein KRAS --species 9606 --limit 10
```

## Outputs
- `output/ppi_network.csv` — tabular interaction data
- `output/ppi_barchart.png` — bar chart of top partners by combined_score
- Console summary of top interactions

## Logic
1. Query STRING API: `https://string-db.org/api/json/network?identifiers={protein}&species={species}&limit={limit}`
2. Parse JSON response into DataFrame
3. Extract partner protein names and combined_score
4. Sort by combined_score descending
5. Save CSV and bar chart

## Key Concepts
- REST API consumption with requests
- STRING database protein interaction scores
- matplotlib bar chart visualization

## Verification Checklist
- [ ] `--help` works
- [ ] API query returns valid JSON
- [ ] CSV saved with correct columns
- [ ] Bar chart saved as PNG
- [ ] Console prints top interactions

## Risks
- STRING API may rate-limit or be temporarily unavailable
- Protein identifier may not resolve (handle gracefully)
