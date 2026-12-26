"""# Import Libraries"""

import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

"""# Data Ingestion"""

BASE_DIR = Path.cwd()
file_path = Path("/content/online_retail_II.xlsx")

try:
    retail_2009 = pd.read_excel(file_path,sheet_name="Year 2009-2010")
    retail_2010 = pd.read_excel(file_path,sheet_name="Year 2010-2011")

    # Combining the two sheets of Online Retail
    retail = pd.concat([retail_2009, retail_2010],ignore_index=True)

    print("Online Retail Dataset shape:", retail.shape)
    print("\nOnline Retail Dataset columns:")
    print(retail.columns.tolist())
except Exception as e:
    print(f"Could not load Online Retail II: {e}")
