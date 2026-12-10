# Data Description

All files are stored under `dataset/data/`.

## Exchange-rate series

| File | Description | Columns |
|---|---|---|
| `exchange_rate.csv` | Daily USD/CNY main-experiment series | `time`, `rate` |
| `USDCNY_2020_2026.csv` | USD/CNY extended-sample series | `time`, `rate` |
| `USDCNY_Compact.csv` | Compact USD/CNY series | `time`, `rate` |
| `USDCNY_Exchange_Rate.xlsx` | Daily USD/CNY-style quote table | `ts_code`, `trade_date`, bid/ask OHLC fields, `tick_qty` |
| `EUR_CNY_Exchange_Rate.csv` | Daily EUR/CNY series | `Date`, `Price`, `Open`, `High`, `Low`, `Vol.`, `Change %` |

## External variables

| File | Description | Frequency | Main columns |
|---|---|---|---|
| `DTWEXBGS_US_Dollar_Index.csv` | US dollar trade-weighted index | Daily | `observation_date`, `DTWEXBGS` |
| `VIX_Historical_Data.csv` | VIX history | Daily | `Date`, `Close`, `Open`, `High`, `Low`, `Volume`, `Change_Pct` |
| `Gold_Futures_Historical_Data.csv` | Gold futures history | Daily | `Date`, `Close`, `Open`, `High`, `Low`, `Volume`, `Change_Pct` |
| `DCOILBRENTEU_Brent_Crude_Oil.csv` | Brent crude oil price | Daily | `observation_date`, `DCOILBRENTEU` |
| `M2SL_US_M2.csv` | US M2 | Monthly | `observation_date`, `M2SL` |
| `CN_M1_China_M1.csv` | China M1 amount and growth | Monthly | `date`, `m1_cn_amount_100m_cny`, `m1_cn_yoy_pct` |
| `CN_M2_Comparison.csv` | China M2/M1 amount and growth | Monthly | `date`, `m2_cn_amount_100m_cny`, `m2_cn_yoy_pct`, `m1_cn_amount_100m_cny`, `m1_cn_yoy_pct` |
| `CN_IPR_China_1Y_LPR.csv` | China 1-year LPR | Monthly | `date`, `lpr_1y_pct` |
| `US_IPR_3M_Treasury_Yield.csv` | US 3-month Treasury yield | Monthly/daily bridge | `observation_date`, `GS3M` |
| `CN_CPI_China_CPI.csv` | China CPI inflation | Monthly | `date`, `cpi_cn_yoy` |
| `US_CPI.csv` | US CPI inflation | Monthly | `date`, `cpi_us_yoy` |
| `BOPGSTB_US_Trade_Balance.csv` | US trade balance | Monthly | `observation_date`, `BOPGSTB` |
| `TRESEGCNM194N_China_FX_Reserves.csv` | China FX reserves | Monthly | `observation_date`, `TRESEGCNM194N` |
| `US_EPU_Economic_Policy_Uncertainty.csv` | US economic policy uncertainty | Monthly | `Year`, `Month`, `News_Based_Policy_Uncert_Index` |
| `US_M1_US_M1.csv` | US M1 amount and growth | Monthly | `date`, `m1_us_amount_billion_usd`, `m1_us_yoy_pct` |

## Units

- Chinese monetary amounts are in 100 million CNY.
- US M1 amount is in billion USD.
- Inflation, growth, LPR, and interest rates are in percent.
- Exchange-rate `rate` and `Price` are levels.
- Monthly series are aligned to the daily calendar by interpolation/forward filling in the notebooks.

## Feature groups

High frequency: DXY, VIX, gold futures, Brent crude, daily FX return, and 5-day FX volatility.

Medium frequency: China-US interest-rate spread, US M2, China M1, US EPU, and China-US M2 ratio.

Low frequency: China-US inflation differential, China FX reserves, US trade balance, China M1 growth, and the 60-day rolling inflation differential.

## Processing notes

- Dates are parsed and sorted chronologically.
- Scalers are fitted on the training data only.
- Training, validation, and test periods are chronological.
- Lagged and rolling features are constructed without future observations.
- CEEMDAN decomposition and sample-entropy partitioning follow the manuscript procedure.
- The processed files reproduce the data used in the paper; consult the original official statistical or market-data provider before redistributing raw source data.

## Source identifiers

The source series identifiers retained in the filenames include `BOPGSTB`, `DCOILBRENTEU`, `DTWEXBGS`, `M2SL`, `TRESEGCNM194N`, and `GS3M`. The exchange-rate, VIX, gold, Chinese CPI/M1/M2/LPR, and EPU files retain the provider-specific naming used during data collection.
