# Step 5 — Page 3 (`Performance`) Charts & Measures

This file maps **each visual on Page 3 (`Performance`)** (replicating Screenshot 3) to its exact Power BI visual type, columns, and DAX measures.

*(Note: The 3 KPI cards at the top-left of Page 3 — `Unique Suppliers`, `Unique Agencies`, and `Zero-Award Lines` — are documented step by step in `02_KPI_Cards_Formulas.md`.)*

---

## Chart 1 (Middle-Left Wide Stacked Column): **Total Award Lines by Year and Month**

Mirrors Screenshot 3's `Total Posts by Year and Month` stacked by `High / Low / Medium`.

- **Power BI Visual:** Stacked column chart
- **X-Axis:**
  1. `GeBIZ_Procurement[award_year]`
  2. `GeBIZ_Procurement[Award Month Name Full]` *(Calculated Column #14, sorted by `award_month`)*
  *(Turn **off** Concatenate labels in X-Axis formatting so Year groups appear below Month names just like Screenshot 3!)*
- **Legend:** `GeBIZ_Procurement[Contract Scale Group]` *(Calculated Column #4: `Low (<=50K)`, `Medium (50K-500K)`, `High (>500K)`)*
- **Y-Axis:** `[Total Award Lines]` *(from `02_KPI_Cards_Formulas.md`)*
- **Legend Colors:**
  - `Low (<=50K)`: `#98C8F5` (Powder Sky Blue)
  - `Medium (50K-500K)`: `#F5C6D6` (Sakura Pastel Pink)
  - `High (>500K)`: `#C8B0E2` (Pastel Lilac Purple)

---

## Chart 2 (Top-Right Stacked Column): **Total Award Lines by Award Day**

Mirrors Screenshot 3's `Total Posts by Post Day` (`Wednesday, Thursday, Saturday, Monday...` sorted descending).

- **Power BI Visual:** Stacked column chart
- **X-Axis:** `GeBIZ_Procurement[Award Day Name]` *(Calculated Column #12)*
- **Legend:** `GeBIZ_Procurement[Contract Scale Group]` *(Calculated Column #4)*
- **Y-Axis:** `[Total Award Lines]`
- **Sort:** Click `...` on visual -> **Sort axis** -> `[Total Award Lines]` -> **Sort descending** (so `Wednesday`, `Thursday`, `Friday`, `Tuesday`, `Monday`, `Saturday`, `Sunday` appear in descending order).
- **Legend Colors:** Same 3 colors (`#98C8F5`, `#F5C6D6`, `#C8B0E2`).

---

## Chart 3 (Middle-Right 100% Stacked Bar): **Spend Share (%) by Financial Year & Procurement Category**

Mirrors Screenshot 3's `Engagement Rate by Region and Content Category` 100% horizontal stacked bar chart with white percentage labels inside each segment.

- **Power BI Visual:** 100% Stacked bar chart
- **Y-Axis:** `GeBIZ_Procurement[financial_year]`
- **Legend:** `GeBIZ_Procurement[Procurement Category]` *(Calculated Column #1)*
- **X-Axis (Values):** `[Total Awarded Spend]`
- **Explicit % Measure (for Tooltips or Custom Label Check):**
```dax
Category Share % within FY =
DIVIDE (
    [Total Awarded Spend],
    CALCULATE (
        [Total Awarded Spend],
        ALLSELECTED ( GeBIZ_Procurement[Procurement Category] )
    ),
    0
)
```
- **Format String:** `0.00%`
- **Visual Formatting:**
  - Data labels: **On**, Color: `#FFFFFF` (Pure White), Display units: `Auto`, Decimal places: `2`.
  - Segment Colors:
    - `IT & Digital`: `#F5C6D6` (Sakura Pastel Pink)
    - `Works, Infra & Maintenance`: `#98C8F5` (Powder Sky Blue)
    - `Other / Unclassified`: `#C8B0E2` (Pastel Lilac Purple)
    - `General Supplies & Services`: `#A8DADC` (Seafoam Mint)
    - `Advisory, Audit & Research`: `#E6B3A8` (Warm Apricot Peach)
    - `Healthcare & Medical`: `#BEE0CE` (Sage Mist Green)

---

## Chart 4 (Bottom-Left Grouped Column): **Awarded Spend by Quarter and Procurement Category**

Mirrors Screenshot 3's `Engagements by Publish Time and Content Category` grouped column chart with labels above each column.

- **Power BI Visual:** Clustered column chart
- **X-Axis:** `GeBIZ_Procurement[award_quarter]` (`Q1`, `Q2`, `Q3`, `Q4`)
- **Legend:** `GeBIZ_Procurement[Procurement Category]` *(Calculated Column #1)*
- **Y-Axis:** `[Total Awarded Spend]`
- **Visual Formatting:**
  - Data labels: **On**, Position: `Outside end`, Display units: `Billions` (`S$12.4B`), Color: `#6B7280`.
  - Y-Axis: Hidden (clean look like Screenshot 3).
  - Column Colors: Same 6 category pastel colors as Chart 3.

---

## Chart 5A (Bottom-Right, Left Pie): **IT & Digital Spend by Financial Year**

Mirrors Screenshot 3's `Live Stream Views` pie chart.

- **Power BI Visual:** Pie chart
- **Legend:** `GeBIZ_Procurement[financial_year]`
- **Values:** `[IT & Digital Spend]`
- **DAX Measure (`IT & Digital Spend`):**
```dax
IT & Digital Spend =
CALCULATE (
    [Total Awarded Spend],
    GeBIZ_Procurement[Procurement Category] = "IT & Digital"
)
```
- **Format String:** `"S$"#,##0.00,,, "B"`
- **Detail Labels:** `Category, percent of total` (`FY2021`..`FY2025`).
- **Slice Colors:** `#9CD0D9`, `#F5C6D6`, `#98C8F5`, `#C8B0E2`, `#BEE0CE`.

---

## Chart 5B (Bottom-Right, Right Pie): **Works & Infra Spend by Financial Year**

Mirrors Screenshot 3's `Video Views` pie chart.

- **Power BI Visual:** Pie chart
- **Legend:** `GeBIZ_Procurement[financial_year]`
- **Values:** `[Works & Infra Spend]`
- **DAX Measure (`Works & Infra Spend`):**
```dax
Works & Infra Spend =
CALCULATE (
    [Total Awarded Spend],
    GeBIZ_Procurement[Procurement Category] = "Works, Infra & Maintenance"
)
```
- **Format String:** `"S$"#,##0.00,,, "B"`
- **Detail Labels:** `Category, percent of total` (`FY2021`..`FY2025`).
- **Slice Colors:** `#F5C6D6`, `#C8B0E2`, `#98C8F5`, `#BEE0CE`, `#89B4E8`.
