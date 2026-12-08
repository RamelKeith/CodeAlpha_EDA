from pathlib import Path
import pandas as pd

def run_eda(csv_path: Path) -> pd.DataFrame:
    """Loads a dataset, audits data quality, and prints summary/group insights."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found at: {csv_path}")

    df = pd.read_csv(csv_path)

    # Prevent pandas from truncating columns in narrow terminal output
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 120)
        
        # Normalize price column name if needed ('price' vs 'price_gbp')
    price_col = "price_gbp" if "price_gbp" in df.columns else "price"

    print("=== 1. SHAPE & DATA TYPES === ")
    print(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
    print(df.dtypes)

    print("\n=== 2. MISSING VALUES & DUPLICATES ===")
    print(df.isnull().sum())
    print(f"Duplicate titles: {df.duplicated(subset=['title']).sum()}")

    print("\n=== 3. NUMBERIC SUMMARY & OUTLIERS (IQR METHOD) ===")
    print(df[[price_col, "rating"]].describe().round(2))

    q1 = df[price_col].quantile(0.25)
    q3 = df[price_col].quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = df[(df[price_col] < lower_bound) | (df[price_col] > upper_bound)]
    print(f"IQR bounds: [{lower_bound:.2f}, {upper_bound:.2f}] -> Outliers found: {len(outliers)}")

    print("\n=== 4. BREAKDOWN BY STAR RATING ===")
    grouped = (
        df.groupby("rating")
            .agg(
                count=("title", "count"),
                avg_price=(price_col, "mean"),
                median_price=(price_col, "median"),
                in_stock_count=("in_stock", "sum"),
            )
            .round(2)
        )
    print(grouped)

    corr = df[price_col].corr(df["rating"])
    print(f"\nCorrelation between {price_col} vs. rating: {corr:.4f}")

    return df

if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    dataset_file = base_dir / "scraped_dataset.csv"
    run_eda(dataset_file)