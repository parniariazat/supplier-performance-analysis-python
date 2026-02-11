import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


np.random.seed(42)

suppliers = [f"Supplier_{i}" for i in range(1, 11)]

data = {
    "supplier": suppliers,

    # Lead time (days)
    "lead_time_days": np.random.randint(5, 20, size=10),

    # Delay rate (%)
    "delay_rate": np.random.uniform(2, 15, size=10),

    # Defect rate (%)
    "defect_rate": np.random.uniform(0.5, 8, size=10),

    # Unit price ($)
    "unit_price": np.random.uniform(8, 20, size=10)
}

df = pd.DataFrame(data)

# saving dataset
df.to_excel("supplier_data.xlsx", index=False)

df

# ------------------------------------------

# external folder
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# reading data
df = pd.read_excel("supplier_data.xlsx")


# normalization
# normalized = (max - value) / (max - min)

def normalize_inverse(series):
    return (series.max() - series) / (series.max() - series.min())

df["lead_time_score"] = normalize_inverse(df["lead_time_days"])
df["delay_score"] = normalize_inverse(df["delay_rate"])
df["defect_score"] = normalize_inverse(df["defect_rate"])
df["price_score"] = normalize_inverse(df["unit_price"])


# weights
weights = {
    "lead_time_score": 0.30,
    "delay_score": 0.25,
    "defect_score": 0.25,
    "price_score": 0.20
}


# calculating the final score
df["supplier_score"] = (
    df["lead_time_score"] * weights["lead_time_score"] +
    df["delay_score"] * weights["delay_score"] +
    df["defect_score"] * weights["defect_score"] +
    df["price_score"] * weights["price_score"]
)


# ranking
df["rank"] = df["supplier_score"].rank(ascending=False, method="dense")
df = df.sort_values("rank")

# saving output
df.to_excel(OUT_DIR / "supplier_ranking.xlsx", index=False)


# ranking charts
plt.figure(figsize=(8, 4.5))
plt.bar(df["supplier"], df["supplier_score"])
plt.title("Supplier Performance Ranking")
plt.xlabel("Supplier")
plt.ylabel("Score")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(OUT_DIR / "supplier_ranking.png", dpi=200)
plt.close()

print("Analysis completed. Files saved in outputs_supplier/")
df[["supplier", "supplier_score", "rank"]]

