"""Phase 84 — STRING PPI Network: Query STRING DB for protein interactions."""
import sys
import os

if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

import argparse
import requests
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def query_string(protein: str, species: int, limit: int) -> pd.DataFrame:
    """Query STRING API for protein-protein interactions."""
    url = "https://string-db.org/api/json/network"
    params = {
        "identifiers": protein,
        "species": species,
        "limit": limit,
    }
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    if not data:
        print(f"No interactions found for {protein} (species {species}).")
        return pd.DataFrame()
    df = pd.DataFrame(data)
    return df


def make_barchart(df: pd.DataFrame, protein: str, out_path: str) -> None:
    """Create a horizontal bar chart of top interaction partners by combined_score."""
    # Determine partner name column
    if "preferredName_B" in df.columns:
        partner_col = "preferredName_B"
    elif "preferredName_A" in df.columns:
        partner_col = "preferredName_A"
    else:
        partner_col = df.columns[1]

    plot_df = df[[partner_col, "score"]].copy()
    plot_df = plot_df.sort_values("score", ascending=True)

    fig, ax = plt.subplots(figsize=(8, max(4, len(plot_df) * 0.4)))
    ax.barh(plot_df[partner_col], plot_df["score"], color="#4C72B0")
    ax.set_xlabel("Combined Score")
    ax.set_title(f"STRING PPI Partners for {protein}")
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Bar chart saved: {out_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Query STRING DB for protein-protein interactions and plot results.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--protein", default="KRAS", help="Protein name to query")
    parser.add_argument("--species", type=int, default=9606, help="NCBI species ID")
    parser.add_argument("--limit", type=int, default=10, help="Max interaction partners")
    args = parser.parse_args()

    os.makedirs("output", exist_ok=True)

    print(f"Querying STRING for {args.protein} (species={args.species}, limit={args.limit})...")
    df = query_string(args.protein, args.species, args.limit)

    if df.empty:
        print("No data returned. Exiting.")
        return

    # Identify partner and score columns
    if "preferredName_B" in df.columns:
        partner_col = "preferredName_B"
    elif "preferredName_A" in df.columns:
        partner_col = "preferredName_A"
    else:
        partner_col = df.columns[1]

    summary = df[[partner_col, "score"]].sort_values("score", ascending=False)
    print(f"\nTop {len(summary)} interaction partners:")
    print(summary.to_string(index=False))

    csv_path = "output/ppi_network.csv"
    df.to_csv(csv_path, index=False)
    print(f"\nFull data saved: {csv_path}")

    make_barchart(summary, args.protein, "output/ppi_barchart.png")


if __name__ == "__main__":
    main()
