import sys
from pathlib import Path

import pandas as pd

# Add the parent directory to Python's search path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
FORMATION_ROOT = PROJECT_ROOT.parent
sys.path.insert(0, str(FORMATION_ROOT))

# Import our reusable loading function
from src_shared.utils.data_loading import load_dataset


def extract_data():
    """
    Extract the raw supply chain dataset.

    Returns:
        pd.DataFrame: Raw dataset.
    """

    file_path = "data/raw/DataCoSupplyChainDataset.csv"

    df = load_dataset(file_path)

    print("Data extraction completed.")
    print(f"Dataset shape: {df.shape}")

    return df



if __name__ == "__main__":
    df = extract_data()

    print(df.head())
    print(df.info())