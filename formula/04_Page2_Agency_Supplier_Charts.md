# Step 4 — Page 2 (`Agency & Supplier`) Charts & Measures

This file maps **each visual on Page 2** (replicating Screenshot 2: *Content Analysis*) to its exact Power BI visual type, columns, and DAX measures.

---

## Visual 1 (Top-Left Donut): **Award Lines by Tender Structure**

Mirrors Screenshot 2's `Posts by Content Type` 2-slice donut (`Organic 82.99%` / `Sponsored 17.01%`).

- **Power BI Visual:** Donut chart
- **Legend:** `GeBIZ_Procurement[Tender Structure]` *(Calculated Column #8: `Single-Line Tender` vs `Split Tender`)*
- **Values:** `[Total Award Lines]` *(from `02_KPI_Cards_Formulas.md`)*
- **Additional Measure for Tooltip (`Tender Structure %`):**
```dax
Tender Structure % =
DIVIDE (
    [Total Award Lines],
    CALCULATE ( [Total Award Lines], ALLSELECTED ( GeBIZ_Procurement[Tender Structure] ) ),
    0
)
```
- **Format String:** `0.00%`
- **Slice Colors:**
  - `Single-Line Tender`: `#A8DADC` (Seafoam Mint)
  - `Split Tender`: `#F9A0BA` (Rose Highlight Pink)

---

## Visual 2 (Top-Right Horizontal Pills): **Procurement Category Filter Pills**

Mirrors Screenshot 2's 6 horizontal platform buttons (`Facebook | Instagram | LinkedIn | TikTok | X.com | YouTube`).

- **Power BI Visual:** Slicer (New **Button slicer** or classic Slicer set to **Tile** layout, 1 row × 6 columns)
- **Field:** `GeBIZ_Procurement[Procurement Category]` *(Calculated Column #1)*
- **Styling:**
  - Fill: `#F5F1FA` (default), `#DFD3EC` (selected)
  - Border: `#C8BBE0`, `1 px`
  - Font: `Segoe UI`, `10 pt`, `#374151`

---

## Visual 3 (Middle-Right Table): **Procurement Award Details**

Mirrors Screenshot 2's clean multi-column scrollable data table (`Post ID | Platform | Post Type | Region | ...`).

- **Power BI Visual:** Table
- **Columns & Measures to place in `Columns` well (in order):**
  1. `GeBIZ_Procurement[tender_no]` (rename to `Tender No`)
  2. `GeBIZ_Procurement[agency]` (rename to `Agency`)
  3. `GeBIZ_Procurement[Procurement Category]` (rename to `Category`)
  4. `GeBIZ_Procurement[tender_detail_status]` (rename to `Status`)
  5. `GeBIZ_Procurement[supplier_name_clean]` (rename to `Supplier`)
  6. `[Total Awarded Spend]` (rename to `Awarded Amt`, Format: `"S$"#,##0`)
  7. `GeBIZ_Procurement[Contract Tier]` (rename to `Contract Tier`)
- **Styling:**
  - Style preset: `Minimal`
  - Column headers: `#FFFFFF` background, `#1F242D` text, `Segoe UI Semibold` `10 pt`
  - Gridlines: Horizontal `#F1E8EE`, Vertical off

---

## Visual 4 (Bottom-Left Bubble / Concentration Visual): **Top 12 Suppliers by Awarded Spend**

Mirrors Screenshot 2's bottom-left bubble visual (`153M` / `82M` azure blue bubbles) while remaining **100% grounded in the GeBIZ dataset** (which contains Singapore suppliers rather than multi-country coordinates).

- **Power BI Visual:** **Treemap** OR **Scatter Chart** (Bubble chart)
  *(If using a custom Power BI visual like **Packed Bubble**, bind Category = `supplier_name_clean`, Size = `[Total Spend (Excl Unknown)]`. With native Power BI, **Scatter Chart** or **Treemap** works out of the box!)*
- **Step 4a — Measure (`Total Spend (Excl Unknown)`):**
```dax
Total Spend (Excl Unknown) =
CALCULATE (
    [Total Awarded Spend],
    GeBIZ_Procurement[Is Unknown Supplier] = FALSE ()
)
```
- **Format String:** `"S$"#,##0,,, "B"` (or `"S$"#,##0,, "M"`)
- **Step 4b — Measure (`Award Lines (Excl Unknown)`):**
```dax
Award Lines (Excl Unknown) =
CALCULATE (
    [Total Award Lines],
    GeBIZ_Procurement[Is Unknown Supplier] = FALSE ()
)
```
- **Format String:** `#,##0`
- **Step 4c — Measure (`Avg Contract by Supplier`):**
```dax
Avg Contract by Supplier =
DIVIDE ( [Total Spend (Excl Unknown)], [Award Lines (Excl Unknown)], 0 )
```
- **Visual Filter:** `GeBIZ_Procurement[supplier_name_clean]` -> **Top N = 12** by `[Total Spend (Excl Unknown)]`.
- **Scatter Chart Binding (Native Power BI Bubble):**
  - **Values:** `GeBIZ_Procurement[supplier_name_clean]`
  - **X-Axis:** `[Award Lines (Excl Unknown)]`
  - **Y-Axis:** `[Avg Contract by Supplier]`
  - **Size:** `[Total Spend (Excl Unknown)]`
  - **Markers Color:** `#2E90FA` (Azure Bubble Blue)
  - **Category Labels:** On (`#1F242D`)

---

## Visual 5 (Bottom-Right Dual Line Chart): **Total Spend vs Mega (>5M) Spend by Top 8 Agencies**

Mirrors Screenshot 2's `Impressions and Views by Region` dual-line chart (`#98C8F5` Sky Blue top line + `#F5C6D6` Sakura Pink bottom line, ordered descending).

- **Power BI Visual:** Line chart
- **X-Axis:** `GeBIZ_Procurement[agency]`
- **Visual Filter:** `GeBIZ_Procurement[agency]` -> **Top N = 8** by `[Total Spend (SGD B)]`.
- **Line 1 (`#98C8F5` Powder Sky Blue):** `[Total Spend (SGD B)]` *(created in `03_Page1_Overview_Charts.md`)*
- **Line 2 (`#F5C6D6` Sakura Pastel Pink):** `[Mega (>5M) Spend (SGD B)]`
```dax
Mega (>5M) Spend (SGD B) =
DIVIDE (
    CALCULATE (
        [Total Awarded Spend],
        GeBIZ_Procurement[Contract Tier] = "Mega (>5M)"
    ),
    1000000000,
    0
)
```
- **Format String:** `"S$"#,##0.00"B"`
- **Visual Formatting:**
  - Data labels: **On** for both lines, `Segoe UI`, `9 pt`.
  - Y-Axis: Hidden (clean look like Screenshot 2, since data labels sit directly above each point).
  - X-Axis sort: Descending by `[Total Spend (SGD B)]`.
