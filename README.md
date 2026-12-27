# Kenya GDP Nowcast

I built this to estimate Kenya's quarterly GDP growth before the official figure comes out, and to explain what is driving it. Everything here uses public data that I downloaded myself.

## What it does

* **Nowcast:** estimates GDP growth for the current quarter, about three months before KNBS publishes it.
* **Outlook:** gives a view of growth to the end of 2028, with a range and the main risks.
* **Sector story:** splits GDP into agriculture, industry, services and taxes, and shows which shocks hit which sector.

Growth is always measured against the same quarter a year earlier, in real terms (2016 prices).

## Data

All public:

* **KNBS** quarterly GDP by activity, 2009 Q1 to 2026 Q2, from the CBK quarterly GDP file
* **CBK** interest rates, T bills, credit, money supply (M3), exchange rate, public debt, revenue and spending
* **KNBS Leading Economic Indicators** for monthly cement (some tables were images, so I typed those by hand and checked them against the printed totals)
* **FRED** Brent oil price
* **WFP** rainfall for Kenya, from the Humanitarian Data Exchange
* CPI from KNBS (I joined the old and new bases into one series myself) and Kenyan diesel pump prices, saved in `data/cpi_diesel_monthly.csv`
* Policy and shock dates checked against official and humanitarian reports (Finance Acts, KMD, NDMA, FEWS NET, ACAPS)

## Notebooks

| Notebook | What it covers |
|---|---|
| 01_quarterly_gdp | Loading and checking quarterly GDP |
| 02_monthly_indicators | Monthly indicators turned into quarters |
| 03_real_terms_and_shocks | Real terms, cement and early shock columns |
| 04_first_model | First model and the fair test |
| 05_nowcast_timing | When each input is available, and the nowcast |
| 06_sector_split | Sectors, shocks and the combined model |
| 07_outlook | Outlook to 2028, ranges and what if scenarios |

Each notebook has four parts: the economic questions, the method, results and interpretation, and limitations.

## How I test

* Every model only learns from years before the one it predicts.
* I score on 2015 to 2024 and leave 2020 and 2021 out of the score, because the lockdown swamps everything.
* A new input or model only stays if it cuts the average miss by at least 0.01 points. I set that rule before testing, and I kept it even when it went against what I hoped.

## Main results

**Nowcast.** My best model is simple: last quarter's growth plus real money supply growth. It misses by **0.57 points** on average in normal years from 2015 to 2024. On 2025 Q1 to 2026 Q2, trained only to 2024, it missed by **0.25 points**.

Things that did not help: cement, world oil prices, rainfall numbers, and averaging my model with the sector split once I fixed the drought timing (0.569 against 0.574, below my rule).

**What the sector split shows**

* Services keep growing as a share of GDP (52% in 2010, 58% in 2025) while agriculture shrinks (22% to 17%).
* **COVID** hit services by about 8 points and barely touched agriculture or industry.
* **Drought** takes about 1.7 points off agriculture growth in the quarter after it happens.
* Agriculture grows about 1 point faster with the **fertiliser subsidy**, though the years without it were also COVID and drought years.
* **Fuel VAT** rises in 2018 and 2023 show up in taxes, not in real activity.
* **Elections** and the **interest rate cap** did not show up in any sector.
* The slowdown at the end of 2025 came from agriculture, around very dry short rains.

**Outlook.** My model only beats the long run average one quarter ahead (0.66 against 0.69). From two quarters on, the long run average wins, right out to ten quarters. So my outlook is:

| | Growth |
|---|---|
| 2026 Q3 (nowcast) | 4.91% |
| 2026 Q4 to 2028 Q4 | 5.02% each quarter |
| 80% range | about 3.5% to 6.0% |
| 90% range | about 3.2% to 6.1% |

The range leans down: growth has fallen short of the average by more than it has beaten it, so the risks are mostly on the downside.

**What if, for 2027**

| Scenario | 2027 growth |
|---|---|
| Base case | 5.02% |
| Drought in the 2026 short rains | 4.91% |
| Fertiliser subsidy removed | 4.79% |
| COVID type shock from 2027 Q2 | 1.18% |

## Track record

| Quarter | My nowcast | KNBS figure | Miss |
|---|---|---|---|
| 2026 Q3 | 4.91% | due January 2027 | |

I will add every new nowcast here and grade it when KNBS publishes.

## Limitations

* Shocks are rare: 12 drought quarters, 6 flood quarters and 3 elections, so their sizes are rough.
* The 2025 drought hit agriculture in the same quarter, not a quarter later like past droughts, so my model still misses 2025 Q4.
* Taxes are hard to forecast because they move with Finance Act rate changes and imports, which I don't have in the model.
* The diesel effect in services has a positive sign, so it is probably picking up strong times rather than causing growth.
* I use the latest revised figures, not the first numbers KNBS released at the time.
* For 2026 Q1 the growth rate printed in the CBK file (5.30) does not match growth worked out from the levels (5.06). I use the levels.

## How to run

1. Install Python with pandas, scikit learn, openpyxl and pymupdf.
2. Run the notebooks in order, 01 to 07.
3. The raw WFP rainfall file is too big for this repo. Download the full Kenya file from https://data.humdata.org/dataset/ken-rainfall-subnational and save it as `data/wfp_rainfall_kenya.csv`.

A single script to rebuild everything each quarter is coming next.
