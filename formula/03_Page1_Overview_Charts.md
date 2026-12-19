# Step 3 — Page 1 (`Overview`) Charts & Measures

This file maps **each chart on Page 1 (`Overview`)** to its exact Power BI visual type, columns, and DAX measures.

---

## Chart 1A (Middle-Left, Left Donut): **Spend by Procurement Category**

- **Power BI Visual:** Donut chart
- **Legend:** `GeBIZ_Procurement[Procurement Category]` *(Calculated Column #1)*
- **Values:** `[Total Awarded Spend]` *(from `02_KPI_Cards_Formulas.md`)*
- **Additional Measure for Tooltip / Share % (`Category Spend %`):**
```dax
Category Spend % =
DIVIDE (
    [Total Awarded Spend],
    CALCULATE ( [Total Awarded Spend], ALLSELECTED ( GeBIZ_Procurement[Procurement Category] ) ),
    0
)
```
- **Format String:** `0.00%`
- **Visual Formatting:**
  - Detail labels: `Category, percent of total` (matches external leader-line callouts in Screenshot 1).
  - Slice Colors:
    - `IT & Digital`: `#F9A0BA` (Rose Highlight Pink)
    - `Works, Infra & Maintenance`: `#98C8F5` (Powder Sky Blue)
    - `Other / Unclassified`: `#C8B0E2` (Pastel Lilac Purple)
    - `General Supplies & Services`: `#89B4E8` (Cornflower Periwinkle)
    - `Healthcare & Medical`: `#BEE0CE` (Sage Mist Green)
    - `Advisory, Audit & Research`: `#C7D6F7` (Ice Periwinkle Mist)

---

## Chart 1B (Middle-Left, Right Donut): **Award Lines by Tender Status**

- **Power BI Visual:** Donut chart
- **Legend:** `GeBIZ_Procurement[tender_detail_status]`
- **Values:** `[Total Award Lines]` *(from `02_KPI_Cards_Formulas.md`)*
- **Additional Measure for Tooltip (`Status Share %`):**
```dax
Status Share % =
DIVIDE (
    [Total Award Lines],
    CALCULATE ( [Total Award Lines], ALLSELECTED ( GeBIZ_Procurement[tender_detail_status] ) ),
    0
)
```
- **Format String:** `0.00%`
- **Visual Formatting:**
  - Detail labels: `Category, percent of total`
  - Slice Colors:
    - `Awarded to Suppliers`: `#F9A0BA`
    - `Awarded by Items`: `#98C8F5`
    - `Award by interface record`: `#C8B0E2`
    - `Awarded to No Suppliers`: `#A8DADC`

---

## Chart 2 (Middle-Right Horizontal Bar): **Top 5 Agencies by Total Tenders**

- **Power BI Visual:** Stacked bar chart (or Clustered bar chart)
- **Y-Axis:** `GeBIZ_Procurement[agency]`
- **X-Axis:** `[Total Tenders]` *(from `02_KPI_Cards_Formulas.md`)*
- **Visual Filter:** Drag `GeBIZ_Procurement[agency]` to Filters pane -> Filter type: **Top N** -> Show items: **Top 5** -> By value: `[Total Tenders]`.
- **Conditional Bar Color Measure (`Top Agency Tenders Bar Color`):**
  Highlights the #1 agency bar in Rose Highlight Pink (`#F9A0BA`) and ranks 2–5 in Sakura Pastel Pink (`#F5C6D6`), matching `Total Posts by Hashtag` in Screenshot 1:
```dax
Top Agency Tenders Bar Color =
VAR AgencyRank =
    RANKX (
        ALLSELECTED ( GeBIZ_Procurement[agency] ),
        [Total Tenders],
        ,
        DESC,
        DENSE
    )
RETURN
IF ( AgencyRank = 1, "#F9A0BA", "#F5C6D6" )
```
- **How to apply color:** Format visual -> **Bars** -> **Colors** -> click **`fx`** -> Format style: **Field value** -> Based on field: `[Top Agency Tenders Bar Color]`.
- **Data Labels:** On, Position: `Outside end`, Display units: `Thousands` (e.g., `1.1K`) or `Auto`.

---

## Chart 3 (Bottom-Left Dual Area Chart): **Avg Award Value & Total Spend by Top 8 Agencies**

Mirrors Screenshot 1's `Avg CTR and Engagements by Region` dual-series translucent area chart.

- **Power BI Visual:** Area chart (or Line and clustered column / Area chart with Secondary Y-Axis)
- **X-Axis:** `GeBIZ_Procurement[agency]`
- **Visual Filter:** `GeBIZ_Procurement[agency]` -> **Top N = 8** by `[Total Awarded Spend]`.
- **Series 1 (Primary Y-Axis — Lavender `#C8B0E2`):** `[Total Spend (SGD B)]`
```dax
Total Spend (SGD B) =
DIVIDE ( [Total Awarded Spend], 1000000000, 0 )
```
- **Format String:** `"S$"#,##0.0"B"`
- **Series 2 (Secondary Y-Axis — Seafoam Mint `#A8DADC`):** `[Avg Award (SGD M)]`
```dax
Avg Award (SGD M) =
DIVIDE ( [Avg Award Value], 1000000, 0 )
```
- **Format String:** `"S$"#,##0.0"M"`
- **Visual Formatting:**
  - Turn on **Secondary Y-axis** (in Area chart or Combo chart) so `Total Spend (SGD B)` (`#C8B0E2`) and `Avg Award (SGD M)` (`#A8DADC`) scale cleanly together.
  - Turn on **Data labels** (`S$34.8B`, `S$33.4B`, etc.).
  - Sort X-Axis by `[Total Spend (SGD B)]` Ascending or Descending.

---

## Chart 4 (Bottom-Right Horizontal Bar): **Top 5 Agencies by Awarded Spend**

Mirrors Screenshot 1's `Total Clicks by Hashtag`.

- **Power BI Visual:** Stacked bar chart
- **Y-Axis:** `GeBIZ_Procurement[agency]`
- **X-Axis:** `[Total Awarded Spend]`
- **Visual Filter:** `GeBIZ_Procurement[agency]` -> **Top N = 5** by `[Total Awarded Spend]`.
- **Conditional Bar Color Measure (`Top Agency Spend Bar Color`):**
```dax
Top Agency Spend Bar Color =
VAR AgencyRank =
    RANKX (
        ALLSELECTED ( GeBIZ_Procurement[agency] ),
        [Total Awarded Spend],
        ,
        DESC,
        DENSE
    )
RETURN
IF ( AgencyRank = 1, "#F9A0BA", "#F5C6D6" )
```
- **Data Labels:** On, Position: `Outside end`, Display units: `Billions` (`S$34.8B`).

---

## Shared Left Sidebar Slicers (All Pages)

1. **Financial Year Tiles:**
   - Visual: **Slicer** -> Style: **Tile** -> Field: `GeBIZ_Procurement[financial_year]`
   - Selection: Multi-select or Single-select; Background `#F5F1FA`, Border `#C8BBE0`.
2. **Quarter Dropdown:**
   - Visual: **Slicer** -> Style: **Dropdown** -> Field: `GeBIZ_Procurement[award_quarter]`
3. **Contract Tier Checkboxes:**
   - Visual: **Slicer** -> Style: **Vertical list** -> Field: `GeBIZ_Procurement[Contract Tier]` *(Calculated Column #2)*
4. **Clear Filter Button:**
   - **Insert** -> **Buttons** -> **Clear all slicers** (or **Bookmark** reset button), styled as rounded pill `#ECE5F4`.
