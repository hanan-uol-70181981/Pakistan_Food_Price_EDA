from pathlib import Path
import pandas as pd

URL = "https://huggingface.co/datasets/junaid008/pak_food_prices/resolve/main/csv/pak_food_prices.csv"
OUT = Path("data/pak_food_prices.csv")
OUT.parent.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(URL)
df.to_csv(OUT, index=False)
print("Saved", OUT, "with shape", df.shape)
