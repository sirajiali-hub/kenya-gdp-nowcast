# Kenya GDP Nowcast

I built this to estimate Kenya's quarterly GDP growth before the official figure comes out, and to explain what is driving it. Everything here uses public data that I downloaded myself.

## What it does

* **Nowcast:** estimates GDP growth for the current quarter, about three months before KNBS publishes it.
* **Outlook:** gives a view of growth to the end of 2028, with a range and the main risks.
* **Sector story:** splits GDP into agriculture, industry, services and taxes, and shows which shocks hit which sector.
* **Model check:** compares my model with ARIMA, random forest, XGBoost and simple benchmarks, and tests if any gap is real or luck.

Growth is always measured against the same quarter a year earlier, in real terms (2016 prices).

## Data

All public:

* KNBS quarterly GDP by activity, 2009 Q1 to 2026 Q2, from the CBK quarterly GDP file
* CBK interest rates, T bills, credit, money supply (M3), exchange rate, public debt, revenue and spending
* CBK banking survey, for banks' lending to government and to the private sector, monthly since 1997
* CBK domestic debt by instrument, monthly since 1999
* KNBS Quarterly Balance of Payments reports, 2014 Q1 to 2026 Q2 (current account, remittances, exports, imports)
* KNBS Leading Economic Indicators for monthly cement (some tables were images, so I typed those by hand and checked them against the printed totals)
* FRED Brent oil price
* WFP rainfall for Kenya, from the Humanitarian Data Exchange
* Daily temperature for four farming towns from ERA5 through Open Meteo
* NOAA Niño 3.4 sea temperature, for El Niño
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
| 06_sector_split | Sectors, shocks, extra drivers and the combined model |
| 07_outlook | Outlook to 2028, ranges and what if scenarios |
| 08_model_comparison | ARIMA, rolling windows, XGBoost, random forest and direction forecasts against my model |

Each notebook has four parts: the economic questions, the method, results and interpretation, and limitations.

## How I test

* Every model only learns from years before the one it predicts.
* I score on 2015 to 2024 and leave 2020 and 2021 out of the score, because the lockdown swamps everything.
* A new input or model only stays if it cuts the average miss by at least 0.01 points. I set that rule before testing, and I kept it even when it went against what I hoped.
* When a gain passes that rule, I also check that it holds year after year, and on 2025 Q1 to 2026 Q2, which the backtest never saw.
* When comparing models, I use a Diebold Mariano test to see if a gap could just be luck.

## Main results

**Nowcast.** My best model is simple: last quarter's growth plus real money supply growth. It misses by 0.57 points on average in normal years from 2015 to 2024. On 2025 Q1 to 2026 Q2, trained only to 2024, it missed by 0.25 points. It also gets the direction right (growth speeding up or slowing down) in 22 of 32 quarters.

**Other models did not beat it** on the same 32 quarters:

| Model | Average miss |
|---|---|
| My simple model | 0.574 |
| Random forest | 0.640 |
| ARIMA | 0.687 |
| XGBoost | 0.704 |
| Long run average | 0.705 |
| Same as last quarter | 0.763 |

Training only on the last 5 or 8 years did slightly better (0.557 and 0.550), but the Diebold Mariano test says that gain could easily be luck, so I kept all years.

**Things that did not help:** cement, world oil prices, rainfall numbers, heat, El Niño, vegetation (NDVI), tea production (came closest, but worse on 2025 to 2026), tax revenue, total revenue, government spending, inflation, diesel prices, the T bill rate, real private credit at the GDP level, the lending rate, the current account, remittances, exports and imports, government domestic debt, banks' lending to government, base effects (growth four quarters back), mobile money (it tracks M-Pesa spreading and payment habits more than spending), and averaging my model with the sector split (0.571 against 0.574, below my rule).

**How good can it get.** KNBS's first estimates differ from today's figures by 0.26 points on average across 14 quarters from 2021 to 2026 (0.18 since 2023). No nowcast can be judged more finely than that, so my 0.574 still has room to improve. KNBS's first estimates also tend to be too high: 11 of the 14 were later revised down. My biggest misses are mostly too low, often when agriculture bounces back after a drought (2018 and 2023).

**What the sector split shows**

* Services keep growing as a share of GDP (52% in 2010, 58% in 2025) while agriculture shrinks (22% to 17%).
* COVID hit services by about 8 points and barely touched agriculture or industry.
* Drought takes about 1.7 points off agriculture growth in the quarter after it happens.
* Agriculture grows about 1 point faster with the fertiliser subsidy, though the years without it were also COVID and drought years.
* Real private credit growth helps forecast industry.
* Fuel VAT rises in 2018 and 2023 show up in taxes, not in real activity.
* Elections and the interest rate cap did not show up in any sector.
* The slowdown at the end of 2025 came from agriculture, around very dry short rains.

**Government borrowing.** When the government borrows faster at home, lending rates are higher in the same quarter, but on average banks do not lend less to businesses. The exception is late 2024 to mid 2025, when banks' lending to government grew 25 to 48% while business lending was close to zero, at the highest real rates. Business lending had already slowed earlier in 2024, so high rates started it and the move into government paper added to it.

**Outlook.** My model only beats the long run average one quarter ahead (0.66 against 0.69). From two quarters on, the long run average wins, right out to ten quarters, and ARIMA never beats it either. So my outlook is:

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

I add every new nowcast to `data/forecast_tracker.csv`, and it is graded automatically when KNBS publishes.

## Limitations

* 32 test quarters is too few to prove one model is best. Even my model's lead over the simple benchmarks is not clearly significant.
* Shocks are rare: 12 drought quarters, 6 flood quarters and 3 elections, so their sizes are rough.
* The 2025 drought hit agriculture in the same quarter, not a quarter later like past droughts, so my model still misses 2025 Q4.
* Taxes are hard to forecast because they move with Finance Act rate changes and imports, which I don't have in the model.
* The diesel effect in services has a positive sign, so it is probably picking up strong times rather than causing growth.
* I use the latest revised figures, not the first numbers KNBS released at the time. KNBS revises the current account a lot, and in 2025 it raised its trade figures (2023 Q2 exports went from 249.6 to 383.4 billion), so I linked the old and new numbers.
* From June 2023 CBK counts IMF money lent on to the government as domestic debt (about 96 billion in one month). I tested debt both with and without it, with the same result.
* For 2026 Q1 the growth rate printed in the CBK file (5.30) does not match growth worked out from the levels (5.06). I use the levels.
* I tested every model with training back to 2001, using KNBS growth on 2001 prices and World Bank CPI to rebuild real M3. My simple model stayed best (0.575 against 0.574 from 2010, no gain). Random forest and XGBoost got worse with more history (0.715 and 0.965). So I train from 2010 only.

## How to run

* Install the packages in `requirements.txt` (pandas, scikit learn, statsmodels, xgboost, openpyxl, pymupdf and Jupyter).
* Run `python run_all.py`. It runs notebooks 01 to 07 in order, then grades any nowcast that KNBS has now published.
* Or with Docker: `docker build -t kenya-gdp-nowcast .` then `docker run -v "$PWD":/app kenya-gdp-nowcast`.
* Notebook 08 is a one off comparison, so run it on its own.

## Automation

* Every push that changes the data or notebooks rebuilds everything on GitHub Actions and commits the updated results.
* On the 1st of January, April, July and October a checklist opens as a GitHub issue, with what to download that quarter and the latest rainfall.
* The only manual steps are downloading the CBK and KNBS files (their sites block automatic downloads) and updating shock dates when something new happens.
