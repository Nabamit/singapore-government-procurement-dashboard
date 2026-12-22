# Singapore Government Procurement (GeBIZ, FY2021–FY2025): Complete Project Report

> **End-to-End Analytics & Business Intelligence Case Study**  
> A complete narrative walkthrough from **raw GeBIZ procurement records** -> **data inspection & cleaning** -> **feature engineering & statistical EDA** -> **Power BI calculated columns & step-by-step DAX measures** -> **3-page executive dashboard design**.

---

## Executive Summary

Public procurement is one of the largest channels of government spending in Singapore. Using five full Singapore Financial Years of tender award data from **GeBIZ (FY2021–FY2025: April 1, 2021 – March 31, 2026)**, this project converts **18,464 raw procurement award lines** representing **S\$123.82 billion** across **113 government agencies**, **12,052 unique tenders**, and **6,147 standardized suppliers** into an interactive, three-page Power BI executive dashboard (and matching Streamlit companion app).

---

## 1. Story Start — Understanding the Raw Data

### 1.1 What the Raw Dataset Looked Like
The project began with the raw GeBIZ export `sg_government_procurement_gebiz.csv`:
- **Dimensions:** `18,464 rows × 7 columns`
- **Memory Usage:** `9.27 MB`
- **Time Span:** `2021-04-01` to `2026-03-31` (`1,443` distinct award dates)

Each row in the dataset represents an **award line item** rather than always a single whole tender. When a tender is awarded to multiple suppliers or split item-by-item, the same `tender_no` repeats across multiple rows.

### 1.2 Raw Column Names & Domain Meaning

| # | Raw Column | Data Type | Unique Values | Meaning & Business Context |
|---|---|---|---|---|
| 1 | `tender_no` | `object` | `12,052` | Official GeBIZ tender reference ID (repeats for split awards) |
| 2 | `tender_description` | `object` | `11,769` | Uppercase free-text title/scope of goods, works, or services |
| 3 | `agency` | `object` | `113` | Calling Singapore ministry, statutory board, or government agency |
| 4 | `award_date` | `object` | `1,443` | Date of award stored as day-first text (`D/M/YYYY`, e.g., `14/4/2022`) |
| 5 | `tender_detail_status` | `object` | `4` | Outcome status (`Awarded to Suppliers`, `Awarded by Items`, `Award by interface record`, `Awarded to No Suppliers`) |
| 6 | `supplier_name` | `object` | `6,152` | Winning supplier company name (with suffix/punctuation variations) |
| 7 | `awarded_amt` | `float64` | `13,109` | Awarded value in Singapore Dollars (SGD); `0.0` when un-awarded |

### 1.3 Raw Dataset Sample (`head(5)`)

| tender_no | tender_description | agency | award_date | tender_detail_status | supplier_name | awarded_amt |
|---|---|---|---|---|---|---:|
| `ACR000ETT21000001` | `DESIGN, DEVELOPMENT, CUSTOMIZATION, DELIVERY...` | Accounting And Corporate Regulatory Authority | `6/9/2021` | Awarded to Suppliers | `ALPHA ZETTA PTE. LTD.` | `2,321,600.0` |
| `ACR000ETT21000003` | `SUPPLY, DELIVERY, INSTALLATION, TESTING, COMMI...` | Accounting And Corporate Regulatory Authority | `14/4/2022` | Awarded to Suppliers | `ACCENTURE SG SERVICES PTE. LTD.` | `108,555,723.0` |
| `ACR000ETT21000004` | `INVITATION TO TENDER FOR THE APPLICATION SOFTW...` | Accounting And Corporate Regulatory Authority | `13/4/2022` | Awarded to Suppliers | `CRIMSONLOGIC PTE LTD` | `4,503,450.0` |
| `ACR000ETT22000001` | `FOR PROVISION OF THE APPLICATION SOFTWARE MAIN...` | Accounting And Corporate Regulatory Authority | `28/6/2022` | Awarded to Suppliers | `FPT ASIA PACIFIC PTE. LTD.` | `539,600.0` |
| `ACR000ETT22000003` | `INVITATION TO TENDER FOR THE PROVISION OF THE ...` | Accounting And Corporate Regulatory Authority | `19/3/2023` | Awarded to Suppliers | `CRIMSONLOGIC PTE LTD` | `987,850.0` |

### 1.4 Phase 1 Inspection Findings (What Needed Fixing)
Running an 8-step diagnostic audit in [singapore-government-procurement.ipynb](singapore-government-procurement.ipynb) revealed:
1. **No Missing Values:** `0` nulls across all 7 columns.
2. **Zero Exact Duplicates vs. Legitimate Split Tenders:** `0` full-row duplicates, while **6,412 rows** shared a repeated `tender_no` — meaning deduplication must *not* drop repeated tender IDs.
3. **Hidden Leading/Trailing Spaces:** **40 rows** in `agency` and **1 row** in `supplier_name` contained extra whitespace that would split identical categories in Power BI visuals.
4. **Day-First Date Strings:** `award_date` was plain text in `D/M/YYYY` format (`14/4/2022`), which breaks chronological sorting and risks month/day swaps if parsed without `dayfirst=True`.
5. **Supplier Name Inconsistencies:** Suffix differences like `PTE. LTD.` vs. `PTE LTD` and trailing punctuation inflated raw supplier counts to `6,152`.
6. **Zero-Value Lines (`awarded_amt = 0`):** **643 rows** had `0.0` spend (`639` `"Awarded to No Suppliers"` and `4` `"Awarded by Items"`), requiring explicit flags instead of row deletion so tender outcome rates remain intact.

---

## 2. Cleaning & Preparing the Data

In Phase 2 of the notebook, targeted cleaning transformations converted the 7 raw columns into a clean, dashboard-ready **17-column dataset** (`sg_government_procurement_gebiz_cleaned.csv`):

1. **Whitespace Trimming & Duplicate Check:** Stripped leading/trailing spaces across all column names and text fields (`18,464` rows retained).
2. **Special-Value & Split-Tender Flags:**
   - `is_zero_award`: `True` for the `643` (`3.48%`) lines with `awarded_amt == 0`.
   - `tender_line_count`: Number of award lines per `tender_no` (mean `8.45`, max `135`).
   - `is_split_tender`: `True` for the `8,081` (`43.77%`) rows belonging to multi-line tenders (`tender_line_count > 1`).
3. **Date Parsing & Singapore Financial Year Columns:**
   - Converted `award_date` using `dayfirst=True` (`0` unparsed dates; range `2021-04-01` to `2026-03-31`).
   - Created `award_year`, `award_month`, `award_month_name`, and `award_quarter`.
   - Derived Singapore's fiscal calendar (April 1 – March 31) into `fy_start_year` and `financial_year` (`FY2021` to `FY2025`).
4. **Supplier Name Standardization:**
   - Applied `clean_supplier_name()` (uppercase, collapse spaces, strip periods and trailing commas) to produce `supplier_name_clean`, reducing `6,152` raw names to `6,147` clean names.
5. **Data Type Enforcement:** Numeric `awarded_amt` (`0` negative values) and categorical types for `agency`, `tender_detail_status`, `financial_year`, and `award_quarter`.

### 2.1 Cleaned Dataset Preview (`sg_government_procurement_gebiz_cleaned.csv` — `head(5)`)

| tender_no | agency | award_date | tender_detail_status | awarded_amt | is_zero_award | tender_line_count | is_split_tender | award_year | award_month | award_month_name | award_quarter | fy_start_year | financial_year | supplier_name_clean |
|---|---|---|---|---:|:---:|---:|:---:|---:|---:|---|---|---:|---|---|
| `ACR000ETT21000001` | Accounting And Corporate Regulatory Authority | `2021-09-06` | Awarded to Suppliers | `2,321,600.0` | `False` | `1` | `False` | `2021` | `9` | `Sep` | `Q3` | `2021` | `FY2021` | `ALPHA ZETTA PTE LTD` |
| `ACR000ETT21000003` | Accounting And Corporate Regulatory Authority | `2022-04-14` | Awarded to Suppliers | `108,555,723.0` | `False` | `1` | `False` | `2022` | `4` | `Apr` | `Q2` | `2022` | `FY2022` | `ACCENTURE SG SERVICES PTE LTD` |
| `ACR000ETT21000004` | Accounting And Corporate Regulatory Authority | `2022-04-13` | Awarded to Suppliers | `4,503,450.0` | `False` | `1` | `False` | `2022` | `4` | `Apr` | `Q2` | `2022` | `FY2022` | `CRIMSONLOGIC PTE LTD` |
| `ACR000ETT22000001` | Accounting And Corporate Regulatory Authority | `2022-06-28` | Awarded to Suppliers | `539,600.0` | `False` | `1` | `False` | `2022` | `6` | `Jun` | `Q2` | `2022` | `FY2022` | `FPT ASIA PACIFIC PTE LTD` |
| `ACR000ETT22000003` | Accounting And Corporate Regulatory Authority | `2023-03-19` | Awarded to Suppliers | `987,850.0` | `False` | `1` | `False` | `2023` | `3` | `Mar` | `Q1` | `2022` | `FY2022` | `CRIMSONLOGIC PTE LTD` |

*(Columns `tender_description` and raw `supplier_name` are also retained in the 17-column CSV.)*

---

## 3. Feature Engineering & Exploratory Data Analysis (EDA)

After cleaning, Section 2 of the notebook engineered **7 analytical columns** (expanding the schema to **24 columns** in `sg_government_procurement_gebiz_dashboard_ready.csv`) to support deeper slicing and multi-dimensional analysis:

| Engineered Column | How It Was Built | Why It Was Created |
|---|---|---|
| `contract_tier` | 5 SGD buckets via `pd.cut`: `Zero / No Award`, `Small (<=50K)`, `Medium (50K-500K)`, `Large (500K-5M)`, `Mega (>5M)` | Separates high-volume micro contracts from mega infrastructure awards |
| `tender_total_amt` | `groupby("tender_no")["awarded_amt"].transform("sum")` | Computes whole-tender value across split lines |
| `line_share_of_tender` | `awarded_amt / tender_total_amt` (`0.0` if zero) | Measures how fragmented a tender award is |
| `procurement_category` | Keyword classification of `tender_description` into 6 categories (`IT & Digital`, `Works, Infra & Maintenance`, `Advisory, Audit & Research`, `Healthcare & Medical`, `General Supplies & Services`, `Other / Unclassified`) | Enables domain-level spend & trend breakdowns |
| `is_no_award_status` | Detects `"No Supplier"` in `tender_detail_status` | Tracks unsuccessful/un-awarded tender lines |
| `is_unknown_supplier` | Detects `"UNKNOWN"` or blank `supplier_name_clean` (`639` rows) | Prevents `"UNKNOWN"` from appearing as a top supplier |
| `log10_awarded_amt` | `log10(clip(awarded_amt, min=1.0))` | Stabilizes extreme SGD skewness for distributions, boxplots, and ANOVA |

### 3.1 Engineered Columns Preview (`head(5)`)

| tender_no | procurement_category | contract_tier | awarded_amt | tender_total_amt | line_share_of_tender | is_no_award_status | is_unknown_supplier | log10_awarded_amt |
|---|---|---|---:|---:|---:|:---:|:---:|---:|
| `ACR000ETT21000001` | `IT & Digital` | `Large (500K-5M)` | `2,321,600.0` | `2,321,600.0` | `1.00` | `False` | `False` | `6.37` |
| `ACR000ETT21000003` | `IT & Digital` | `Mega (>5M)` | `108,555,723.0` | `108,555,723.0` | `1.00` | `False` | `False` | `8.04` |
| `ACR000ETT21000004` | `IT & Digital` | `Large (500K-5M)` | `4,503,450.0` | `4,503,450.0` | `1.00` | `False` | `False` | `6.65` |
| `ACR000ETT22000001` | `IT & Digital` | `Large (500K-5M)` | `539,600.0` | `539,600.0` | `1.00` | `False` | `False` | `5.73` |
| `ACR000ETT22000003` | `IT & Digital` | `Large (500K-5M)` | `987,850.0` | `987,850.0` | `1.00` | `False` | `False` | `5.99` |

### 3.2 Key Analytical Findings from Univariate, Bivariate & Multivariate EDA

1. **Extreme Spend Skewness (Mean vs. Median):**
   - **Total Spend:** **S\$123,821,872,771.73** (`S$123.82B`)
   - **Mean Award:** **S\$6,706,123.96** vs. **Median Award:** **S\$178,450.00** (25th percentile: `S$8,000`; 75th percentile: `S$951,706.32`; 99th percentile: `S$175,004,346.76`; Max: `S$1,814,961,863.00`).
   - Because mega civil/infrastructure awards pull the mean ~37× higher than the median, **both Average and Median Award Value** must appear as KPIs in the dashboard.

2. **Mega-Contract Concentration (Pareto Effect):**

| Contract Tier | Award Lines | % of Lines | Total Spend (SGD) | % of Total Spend |
|---|---:|---:|---:|---:|
| `Mega (>5M)` | `1,982` | `10.73%` | `S$115,440,937,298` (`S$115.44B`) | `93.23%` |
| `Large (500K-5M)` | `4,188` | `22.68%` | `S$7,067,786,873` (`S$7.07B`) | `5.71%` |
| `Medium (50K-500K)` | `5,983` | `32.40%` | `S$1,265,823,270` (`S$1.27B`) | `1.02%` |
| `Small (<=50K)` | `5,668` | `30.70%` | `S$47,324,352` (`S$47.32M`) | `0.04%` |
| `Zero / No Award` | `643` | `3.48%` | `S$0` | `0.00%` |

3. **Procurement Category Breakdown:**
   - `IT & Digital`: `12,531` lines | **S\$77.19B** total | `S$200.0K` median
   - `Works, Infra & Maintenance`: `1,308` lines | **S\$28.37B** total | `S$409.3K` median (highest typical deal size)
   - `Other / Unclassified`: `892` lines | **S\$10.52B** total | `S$168.9K` median
   - `General Supplies & Services`: `2,775` lines | **S\$6.38B** total | `S$95.0K` median
   - `Healthcare & Medical`: `337` lines | **S\$769.00M** total | `S$15.7K` median
   - `Advisory, Audit & Research`: `621` lines | **S\$602.11M** total | `S$178.7K` median

4. **Multi-Year Trajectory (`FY2021–FY2025`):**
   - Spend moved from `S$24.18B` (`FY2021`, `3,951` lines) -> dipped to `S$19.73B` (`FY2022`, `3,484` lines) -> rebounded to `S$21.68B` (`FY2023`, `3,707` lines) -> `S$27.35B` (`FY2024`, `3,531` lines) -> peaked at **`S$30.88B` in `FY2025`** (`3,791` lines).
   - One-way ANOVA across financial years on `log10_awarded_amt` confirmed significant differences in award scale across years (**`F = 13.842`, `p = 2.83e-11`**).

5. **Top Agencies & Suppliers:**
   - **By Total Spend:** `Land Transport Authority` (`S$34.82B`), `Housing and Development Board` (`S$33.37B`), `Ministry of Health-Ministry Headquarter` (`S$10.36B`), `Ministry of Home Affairs - Ministry Headquarter 1` (`S$6.87B`), `Public Utilities Board` (`S$5.75B`).
   - **By Unique Tenders:** `Housing and Development Board` (`1,131`), `Agency for Science, Technology and Research` (`725`), `Public Utilities Board` (`637`), `Land Transport Authority` (`578`), `Ministry of Home Affairs - Ministry Headquarter 1` (`513`).
   - **Top 5 Suppliers (Excl. Unknown):** `RICH CONSTRUCTION COMPANY PTE LTD` (`S$3.54B`), `KTC CIVIL ENGINEERING & CONSTRUCTION PTE LTD` (`S$2.80B`), `WOH HUP (PRIVATE) LIMITED` (`S$2.51B`), `OBAYASHI SINGAPORE PRIVATE LIMITED` (`S$2.39B`), `TEAMBUILD ENGINEERING & CONSTRUCTION PTE LTD` (`S$1.84B`).

6. **Split-Tender Behavior:**
   - `tender_line_count` negatively correlates with `awarded_amt` (**Spearman `rho = -0.479`**, `p < 0.001`; Pearson `r = -0.048`).
   - **85.4%** of `Small (<=50K)` lines come from split tenders, while **78.9%** of `Mega (>5M)` contracts are single-line awards.

---

## 4. Power BI Implementation — Data Model, Calculated Columns & DAX Measures

To reproduce the EDA in an interactive Power BI dashboard, a clean star-ready model was structured around `GeBIZ_Procurement` (18,464 rows), a `Dim_Date` calendar table (`Dim_Date[Date]` -> `GeBIZ_Procurement[award_date]`, 1:Many), and a dedicated `_Measures` folder. Complete step-by-step code lives in [formula/](formula/).

### 4.1 Calculated Columns Built in Power BI ([formula/01_Calculated_Columns.md](formula/01_Calculated_Columns.md))

1. **`Procurement Category`**: Replicates the notebook's 6-category keyword classifier from `tender_description` using `SWITCH(TRUE(), CONTAINSSTRING(...))`. *Powers Page 1 Donut, Page 2 Category Pills & Table, Page 3 100% Stacked Bar & Quarter Column.*
2. **`Contract Tier` & `Contract Tier Sort`**: Segments `awarded_amt` into the 5 contract tiers sorted chronologically from `Zero / No Award` to `Mega (>5M)`. *Powers Left Rail Checkbox Slicer & Page 2 Table.*
3. **`Contract Scale Group` & `Contract Scale Group Sort`**: Groups tiers into 3 clean levels (`Low (<=50K)`, `Medium (50K-500K)`, `High (>500K)`). *Powers Page 3 Stacked Column Charts.*
4. **`Tender Total Amt` & `Line Share of Tender`**: Uses `CALCULATE(SUM(...), ALLEXCEPT(GeBIZ_Procurement, GeBIZ_Procurement[tender_no]))` to calculate whole-tender value and each line's share.
5. **`Tender Structure`**: Maps `is_split_tender` to `"Split Tender"` vs. `"Single-Line Tender"`. *Powers Page 2 Donut.*
6. **`Is No Award Status` & `Is Unknown Supplier`**: Boolean flags for outcome diagnostics and excluding `"UNKNOWN"` from supplier counts/charts.
7. **`Log10 Awarded Amt`**: `LOG10(MAX(GeBIZ_Procurement[awarded_amt], 1))` for log-scale analysis.
8. **`Award Day Name` / `Award Day Sort` & `Award Month Name Full` / `Award Month Year Sort`**: Chronological weekday and `YYYYMM` sorting for Page 3 time-series visuals.

### 4.2 KPI Card Measures ([formula/02_KPI_Cards_Formulas.md](formula/02_KPI_Cards_Formulas.md))

| Page | KPI Card | DAX Formula | Why It Matters |
|---|---|---|---|
| **Overview** | **Total Tenders** | `DISTINCTCOUNT(GeBIZ_Procurement[tender_no])` | Prevents double-counting split tenders (`12,052`) |
| **Overview** | **Total Award Lines** | `COUNTROWS(GeBIZ_Procurement)` | Tracks granular award volume (`18,464`) |
| **Overview** | **Total Awarded Spend** | `SUM(GeBIZ_Procurement[awarded_amt])` | Headline procurement expenditure (`S$123.82B`) |
| **Overview** | **Avg Award Value** | `AVERAGE(GeBIZ_Procurement[awarded_amt])` | Captures overall mean deal size (`S$6.71M`) |
| **Overview** | **Median Award Value** | `MEDIAN(GeBIZ_Procurement[awarded_amt])` | Reveals true typical contract size (`S$178.45K`) despite mega-contract skew |
| **Overview** | **Split Tender Rate** | `DIVIDE([Split Tender Lines], [Total Award Lines], 0)` | Monitors itemization/multi-supplier split prevalence (`43.77%`) |
| **Performance** | **Unique Suppliers** | `CALCULATE(DISTINCTCOUNT(...), Is Unknown Supplier = FALSE())` | Measures supplier base breadth (`6,146` named suppliers) |
| **Performance** | **Unique Agencies** | `DISTINCTCOUNT(GeBIZ_Procurement[agency])` | Tracks active procuring agencies (`113`) |
| **Performance** | **Zero-Award Lines** | `CALCULATE(COUNTROWS(...), is_zero_award = TRUE())` | Flags un-awarded tenders (`643` lines / `3.48%`) |

### 4.3 Chart-by-Chart Measure Mapping Across the 3 Power BI Pages

- **Page 1 — Overview ([03_Page1_Overview_Charts.md](formula/03_Page1_Overview_Charts.md)):**
  - *Spend by Procurement Category* (Donut): `[Total Awarded Spend]` + `[Category Spend %]`
  - *Award Lines by Tender Status* (Donut): `[Total Award Lines]` + `[Status Share %]`
  - *Top 5 Agencies by Total Tenders* & *Top 5 Agencies by Awarded Spend* (Horizontal Bars): `Top N = 5` agency filters with `RANKX`-based conditional color measures (`[Top Agency Tenders Bar Color]`, `[Top Agency Spend Bar Color]`) highlighting Rank #1 in Rose Pink (`#F9A0BA`) and Ranks 2–5 in Sakura Pink (`#F5C6D6`).
  - *Avg Award Value & Total Spend by Top 8 Agencies* (Dual Area Chart): `[Total Spend (SGD B)]` vs. `[Avg Award (SGD M)]` across the Top 8 Agencies.
- **Page 2 — Agency & Supplier ([04_Page2_Agency_Supplier_Charts.md](formula/04_Page2_Agency_Supplier_Charts.md)):**
  - *Award Lines by Tender Structure* (Donut): `[Total Award Lines]` + `[Tender Structure %]`
  - *Category Filter Pills* (Tile Slicer) + *Procurement Award Details* (Table)
  - *Top 12 Suppliers by Awarded Spend* (Bubble / Scatter): `[Total Spend (Excl Unknown)]`, `[Award Lines (Excl Unknown)]`, `[Avg Contract by Supplier]`
  - *Total Spend vs Mega (>5M) Spend by Top 8 Agencies* (Dual-Line Chart): `[Total Spend (SGD B)]` vs. `[Mega (>5M) Spend (SGD B)]`
- **Page 3 — Performance ([05_Page3_Performance_Trends_Charts.md](formula/05_Page3_Performance_Trends_Charts.md)):**
  - *Total Award Lines by Year and Month* & *Total Award Lines by Award Day* (Stacked Columns): `[Total Award Lines]` split by `Contract Scale Group`
  - *Spend Share (%) by Financial Year and Category* (100% Stacked Bar): `[Total Awarded Spend]` + `[Category Share % within FY]`
  - *Awarded Spend by Quarter and Category* (Clustered Column): `[Total Awarded Spend]`
  - *IT & Digital Spend by FY* & *Works & Infra Spend by FY* (Dual Pies): `[IT & Digital Spend]` and `[Works & Infra Spend]`

---

## 5. Visual Design System & Dashboard Implementation

To achieve an executive, clutter-free pastel Power BI look (documented in [colors_and_fonts/](colors_and_fonts/)):
- **Canvas & Card System:** Soft Blush Rose background (`#FDF6F8`) paired with Pure White rounded cards (`#FFFFFF`), hairline `#F1E8EE` borders, and soft lavender shadows, framed by a persistent floating left filter/navigation rail (`#DFD3EC` active pills, `#F5F1FA` FY tiles, `#C8BBE0` borders).
- **Data Palette:** `#F9A0BA` (Rose Highlight Pink), `#F5C6D6` (Sakura Pink), `#98C8F5` (Powder Sky Blue), `#C8B0E2` (Pastel Lilac), `#A8DADC` (Seafoam Mint), `#89B4E8` (Periwinkle), `#BEE0CE` (Sage Mist), `#E6B3A8` (Warm Apricot), and `#2E90FA` (Azure Bubble Blue).
- **Power BI–Compatible Fonts:** **`Segoe UI`** (`Bold`, `Semibold`, `Regular`) for headings, chart labels, and slicers, plus **`DIN`** for KPI callout numbers — both verified as **natively built into Power BI Desktop and Power BI Service** ([fonts_and_powerbi_compatibility.md](colors_and_fonts/fonts_and_powerbi_compatibility.md)), and bundled in [powerbi_theme.json](colors_and_fonts/powerbi_theme.json).
- **Interactive Streamlit Companion App:** Implemented in [app.py](app.py) (`streamlit run app.py`) so all 3 pages and slicers can also be explored directly in Python/browser.

---

## 6. Conclusion & Strategic Takeaways

1. **Manage Mega-Contract Risk:** With `93.23%` of total value (`S$115.44B`) concentrated in just `1,982` `Mega (>5M)` lines, governance and milestone tracking on top transport, housing, and digital infrastructure tenders carry outsized fiscal impact.
2. **Watch Both Mean & Median Metrics:** Relying solely on mean contract size (`S$6.71M`) obscures the operational reality that half of all award lines are `<= S$178.45K` and heavily driven by itemized split tenders (`43.77%` of all rows).
3. **Digital & Infrastructure Acceleration:** `IT & Digital` (`S$77.19B`) and `Works, Infra & Maintenance` (`S$28.37B`) together represent `85.25%` of total spend, with overall annual procurement accelerating to a five-year peak of `S$30.88B` in `FY2025`.
