import pandas as pd
import os

for f in os.listdir():
    if f.endswith('.csv'):
        df_temp = pd.read_csv(f)
        print(f"--- {f} ---")
        print(df_temp.shape)
        print(df_temp.columns.tolist())
        print()