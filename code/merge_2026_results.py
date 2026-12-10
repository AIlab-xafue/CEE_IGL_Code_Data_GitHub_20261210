from pathlib import Path
import sys
import pandas as pd
from openpyxl import load_workbook

RUN_NAME = sys.argv[1] if len(sys.argv) > 1 else "2025_2026_lowvol_new3"

RUN_DIR = Path(
    r"saved_runs/USD_CNY_2020_2026/regime_tests"
)

base_path = RUN_DIR / f"baseline_{RUN_NAME}.csv"
cee_path = RUN_DIR / f"cee_{RUN_NAME}.csv"

if not base_path.exists():
    raise FileNotFoundError(
        f"File not found:{base_path}\n"
        "Please run the last save cell in base_model_new.ipynb first."
    )
if not cee_path.exists():
    raise FileNotFoundError(
        f"File not found:{cee_path}\n"
        "Please run the final save cell in multi_CEEMDAN_best_new.ipynb first."
    )

base = pd.read_csv(base_path)
cee = pd.read_csv(cee_path)
metrics = pd.concat([base, cee], ignore_index=True)

model_order = [
    "RW", "ARIMA", "SVM", "XGBoost",
    "LSTM", "GRU", "Informer",
    "CEE-LSTM", "CEE-GRU", "CEE-Informer", "CEE-IGL"
]
metrics["model"] = pd.Categorical(metrics["model"], categories=model_order, ordered=True)
metrics["RMSE"] = pd.to_numeric(metrics["RMSE"], errors="coerce").round(4)
metrics["MAE"] = pd.to_numeric(metrics["MAE"], errors="coerce").round(4)
metrics["DA"] = pd.to_numeric(metrics["DA"], errors="coerce").round(2)
metrics = metrics.sort_values(["horizon", "model"])

csv_path = RUN_DIR / f"metrics_{RUN_NAME}.csv"
xlsx_path = RUN_DIR / f"metrics_{RUN_NAME}.xlsx"

metrics.to_csv(csv_path, index=False, encoding="utf-8-sig")
metrics.to_excel(xlsx_path, index=False, sheet_name="metrics")

wb = load_workbook(xlsx_path)
ws = wb["metrics"]
for cell in ws["C"][1:]:
    cell.number_format = "0.0000"
for cell in ws["D"][1:]:
    cell.number_format = "0.0000"
for cell in ws["E"][1:]:
    cell.number_format = "0.00"
wb.save(xlsx_path)

print("Merging completed:", csv_path)
print("Merging completed:", xlsx_path)