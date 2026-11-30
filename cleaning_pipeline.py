"""
Mobile-Money Agent Transaction Cleaning Pipeline
Engagement 2: Data Quality Audit, Deduplication, Standardization, Outlier Flagging & Merge Validation
"""

from pathlib import Path
import numpy as np
import pandas as pd


def resolve_input_path(filename: str) -> Path:
    """Locate CSV files whether stored in data/ or the repository root."""
    for candidate in (Path("data") / filename, Path(filename)):
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"Could not find {filename} in 'data/' or repository root.")


def run_pipeline(output_dir: str = "outputs") -> pd.DataFrame:
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    # 1. Load raw datasets
    agents_df = pd.read_csv(resolve_input_path("agents.csv"))
    tx_raw = pd.read_csv(resolve_input_path("agent_transactions.csv"))

    audit_log = {
        "raw_transaction_rows": len(tx_raw),
        "raw_agent_rows": len(agents_df),
    }

    # 2. Deduplication: drop 11 exact duplicates, then 1 conflicting duplicate txn_id (TX00405)
    exact_dups = int(tx_raw.duplicated().sum())
    tx_df = tx_raw.drop_duplicates().copy()

    id_dups = int(tx_df.duplicated(subset=["txn_id"]).sum())
    tx_df = tx_df.drop_duplicates(subset=["txn_id"], keep="first").copy()

    audit_log["exact_duplicates_removed"] = exact_dups
    audit_log["conflicting_id_duplicates_removed"] = id_dups
    audit_log["rows_after_deduplication"] = len(tx_df)

    # 3. Type & String Standardization
    tx_df["txn_id"] = tx_df["txn_id"].astype(str).str.strip()
    tx_df["agent_id"] = tx_df["agent_id"].astype(str).str.strip().str.upper()
    tx_df["txn_type"] = tx_df["txn_type"].astype(str).str.strip().str.lower()
    tx_df["txn_date"] = pd.to_datetime(
        tx_df["txn_date"].astype(str).str.strip(), format="mixed", errors="raise"
    )
    tx_df["amount"] = pd.to_numeric(tx_df["amount"], errors="coerce")

    agents_df["agent_id"] = agents_df["agent_id"].astype(str).str.strip().str.upper()
    agents_df["county"] = agents_df["county"].astype(str).str.strip()
    agents_df["onboarded"] = pd.to_datetime(
        agents_df["onboarded"].astype(str).str.strip(), format="%Y-%m-%d", errors="raise"
    )

    # 4. Missing Amount Imputation (median per agent & txn_type, fallback to txn_type median)
    missing_amounts = int(tx_df["amount"].isna().sum())
    tx_df["amount_imputed"] = tx_df["amount"].isna()
    group_medians = tx_df.groupby(["agent_id", "txn_type"])["amount"].transform("median")
    type_medians = tx_df.groupby("txn_type")["amount"].transform("median")
    tx_df["amount"] = tx_df["amount"].fillna(group_medians).fillna(type_medians)
    audit_log["missing_amounts_imputed"] = missing_amounts

    # 5. Outlier Detection & Flagging (IQR + domain threshold >= KES 50,000)
    q1 = tx_df["amount"].quantile(0.25)
    q3 = tx_df["amount"].quantile(0.75)
    iqr = q3 - q1
    upper_iqr_fence = q3 + 1.5 * iqr
    tx_df["is_iqr_outlier"] = tx_df["amount"] > upper_iqr_fence
    tx_df["is_extreme_outlier"] = tx_df["amount"] >= 50_000
    audit_log["iqr_upper_fence"] = round(float(upper_iqr_fence), 2)
    audit_log["iqr_outliers_flagged"] = int(tx_df["is_iqr_outlier"].sum())
    audit_log["extreme_outliers_flagged"] = int(tx_df["is_extreme_outlier"].sum())

    # 6. Merge Validation against registered agents
    merged_df = tx_df.merge(agents_df, on="agent_id", how="left", indicator=True)
    orphan_df = merged_df[merged_df["_merge"] != "both"].drop(columns=["_merge"]).copy()
    clean_df = merged_df[merged_df["_merge"] == "both"].drop(columns=["_merge"]).copy()

    # Verify no transaction occurred before the agent's onboarding date
    pre_onboarding = int((clean_df["txn_date"] < clean_df["onboarded"]).sum())
    assert pre_onboarding == 0, f"Found {pre_onboarding} transactions prior to agent onboarding!"

    audit_log["orphan_transactions_removed"] = len(orphan_df)
    audit_log["final_cleaned_rows"] = len(clean_df)

    # 7. Programmatic Integrity Assertions
    assert clean_df["txn_id"].is_unique, "Duplicate txn_id found in final cleaned dataset!"
    assert clean_df.isna().sum().sum() == 0, "Unexpected null values remain in final cleaned dataset!"
    assert set(clean_df["txn_type"].unique()) == {"deposit", "withdrawal"}, "Unexpected txn_type values!"
    assert (clean_df["amount"] > 0).all(), "Non-positive transaction amount found!"

    # 8. Export cleaned and quarantined CSVs
    clean_df = clean_df.sort_values("txn_id").reset_index(drop=True)
    clean_csv_path = out_path / "cleaned_agent_transactions.csv"
    orphan_csv_path = out_path / "quarantined_orphan_transactions.csv"

    clean_df.to_csv(clean_csv_path, index=False)
    orphan_df.to_csv(orphan_csv_path, index=False)

    print("=== Mobile-Money Cleaning Pipeline Summary ===")
    for k, v in audit_log.items():
        print(f"{k:34s}: {v}")
    print(f"\nSaved cleaned dataset   -> {clean_csv_path}")
    print(f"Saved orphan records    -> {orphan_csv_path}")

    return clean_df


if __name__ == "__main__":
    run_pipeline()