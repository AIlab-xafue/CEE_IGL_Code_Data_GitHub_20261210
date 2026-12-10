# CEE-IGL: CEEMDAN-Based Frequency-Band Hybrid Exchange-Rate Forecasting

This repository contains the English-translated code and data used in the study:

**CEE-IGL: A CEEMDAN-based frequency-band hybrid model with band-level SHAP analysis for exchange rate forecasting**

## Overview

CEE-IGL combines CEEMDAN decomposition, sample-entropy-based frequency-band partitioning, heterogeneous deep-learning models, forecast fusion, and SHAP-based interpretability analysis.

The pipeline is:

1. Decompose the exchange-rate series into IMFs and a residual with CEEMDAN.
2. Partition IMFs into high-, medium-, and low-frequency bands using median sample entropy.
3. Model the bands with a lightweight Informer-style branch, GRU, and LSTM.
4. Fuse band-level forecasts and reconstruct the exchange-rate forecast.
5. Use SHAP to compare differentiated and full-factor attributions.

The main USD/CNY experiment reports RMSE = 0.0054, MAE = 0.0041, and DA = 72.41% in the 30-day rolling window; the 240-day window reports RMSE = 0.0072, MAE = 0.0059, and DA = 74.06%.

## Repository Structure

```text
code/                  English-translated notebooks and scripts
dataset/data/          CSV/XLSX data files
figures/               English paper figures
DATA_DESCRIPTION.md    Data sources, variables, and units
DATA_DICTIONARY.csv    Machine-readable column list
requirements.txt       Python dependencies
```

## Notebooks

| File | Purpose |
|---|---|
| `multi_CEEMDAN_best.ipynb` | Main USD/CNY pipeline and ablation experiments |
| `multi_CEEMDAN_shap.ipynb` | Differentiated and full-factor SHAP analysis |
| `multi_CEEMDAN_best_EUR.ipynb` | EUR/CNY cross-currency validation |
| `multi_CEEMDAN_best_new.ipynb` | Extended 2020-2026 sample |
| `base_model.ipynb` | USD/CNY baseline models |
| `base_model_EUR.ipynb` | EUR/CNY baseline models |
| `base_model_new.ipynb` | Extended-sample baseline models |
| `pic.ipynb` | Paper figure generation |
| `merge_2026_results.py` | Merge and export extended-sample metrics |

## Environment

```bash
pip install -r requirements.txt
jupyter notebook
```

Recommended order:

```text
1. code/multi_CEEMDAN_best.ipynb
2. code/multi_CEEMDAN_shap.ipynb
3. code/pic.ipynb
```

The EUR/CNY and extended-sample notebooks are independent replications.

## Data and Reproducibility

Data paths inside the notebooks are relative to `code/`, for example:

```text
../dataset/data/exchange_rate.csv
```

The random seed is fixed at 42 where applicable. Deep-learning results can vary slightly because of random initialization, GPU nondeterminism, and SHAP sampling. Model weights, pickle snapshots, cache files, and notebook outputs are excluded; rerunning the notebooks regenerates the required artifacts.

## Citation

Please cite the corresponding paper. Final bibliographic details will be added after publication.
