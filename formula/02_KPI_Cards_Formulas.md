# Step 2 — KPI Card Measures (Step by Step)

This guide gives you **every KPI card measure individually**, stating:
- Which **Dashboard Page** and **KPI Card** uses it
- Which **DAX Measure** to create first
- Exact **Format String** and **Power BI binding instructions**

Create all measures inside the `_Measures` table (**Home** -> **New measure**).

---

## Page 1 (`Overview`) — Top 6 KPI Cards

### KPI 1: **Total Tenders**
- **Purpose:** Counts distinct GeBIZ tender reference numbers (`12,052` unfiltered).
- **Measure Name:** `Total Tenders`
- **DAX Formula:**
```dax
Total Tenders =
DISTINCTCOUNT ( GeBIZ_Procurement[tender_no] )
```
- **Format String:** `#,##0`
- **Power BI Visual:** Card (new) -> Fields: `[Total Tenders]` | Callout Value: `DIN`, `24 pt`, `#1F242D` | Category Label: `"Total Tenders"`, `Segoe UI`, `10 pt`, `#6B7280`.

---

### KPI 2: **Total Award Lines**
- **Purpose:** Counts total tender award line items (`18,464` unfiltered).
- **Measure Name:** `Total Award Lines`
- **DAX Formula:**
```dax
Total Award Lines =
COUNTROWS ( GeBIZ_Procurement )
```
- **Format String:** `#,##0`
- **Power BI Visual:** Card (new) -> Fields: `[Total Award Lines]` | Label: `"Total Award Lines"`.

---

### KPI 3: **Total Awarded Spend**
- **Purpose:** Sums total SGD value awarded (`S$123.82B` unfiltered).
- **Step 3a — Base Numeric Measure (`Total Awarded Spend`):**
```dax
Total Awarded Spend =
SUM ( GeBIZ_Procurement[awarded_amt] )
```
- **Format String:** `"S$"#,##0.00,,, "B"` *(or set Display Units = `Billions` in the Format Pane with Currency Format `"S$"#,##0.00`)*.
- **Step 3b — Optional Dynamic Compact Display Measure (`Total Awarded Spend Label`):**
  If you want automatic `B` / `M` / `K` switching like the reference screenshots (`5bn`, `645M`):
```dax
Total Awarded Spend Label =
VAR Val = [Total Awarded Spend]
RETURN
SWITCH (
    TRUE (),
    Val >= 1000000000, "S$" & FORMAT ( Val / 1000000000, "0.0" ) & "B",
    Val >= 1000000, "S$" & FORMAT ( Val / 1000000, "0.0" ) & "M",
    Val >= 1000, "S$" & FORMAT ( Val / 1000, "0.0" ) & "K",
    "S$" & FORMAT ( Val, "#,##0" )
)
```
- **Power BI Visual:** Card (new) -> Fields: `[Total Awarded Spend]` (with Display Units = Auto/Billions) OR `[Total Awarded Spend Label]`.

---

### KPI 4: **Avg Award Value**
- **Purpose:** Mean awarded amount per line (`S$6.71M` unfiltered).
- **Measure Name:** `Avg Award Value`
- **DAX Formula:**
```dax
Avg Award Value =
AVERAGE ( GeBIZ_Procurement[awarded_amt] )
```
- **Format String:** `"S$"#,##0.00` (set **Display Units = Millions** in Callout Value settings, or use the dynamic label pattern below):
```dax
Avg Award Value Label =
VAR Val = [Avg Award Value]
RETURN
SWITCH (
    TRUE (),
    Val >= 1000000000, "S$" & FORMAT ( Val / 1000000000, "0.00" ) & "B",
    Val >= 1000000, "S$" & FORMAT ( Val / 1000000, "0.00" ) & "M",
    Val >= 1000, "S$" & FORMAT ( Val / 1000, "0.0" ) & "K",
    "S$" & FORMAT ( Val, "#,##0" )
)
```
- **Power BI Visual:** Card (new) -> Fields: `[Avg Award Value]` | Label: `"Avg Award Value"`.

---

### KPI 5: **Median Award Value**
- **Purpose:** Median awarded amount per line (`S$178.45K` unfiltered — crucial because procurement data is heavily right-skewed).
- **Measure Name:** `Median Award Value`
- **DAX Formula:**
```dax
Median Award Value =
MEDIAN ( GeBIZ_Procurement[awarded_amt] )
```
- **Format String:** `"S$"#,##0.0` (set **Display Units = Thousands** in Callout Value settings, or use dynamic label):
```dax
Median Award Value Label =
VAR Val = [Median Award Value]
RETURN
SWITCH (
    TRUE (),
    Val >= 1000000, "S$" & FORMAT ( Val / 1000000, "0.00" ) & "M",
    Val >= 1000, "S$" & FORMAT ( Val / 1000, "0.0" ) & "K",
    "S$" & FORMAT ( Val, "#,##0" )
)
```
- **Power BI Visual:** Card (new) -> Fields: `[Median Award Value]` | Label: `"Median Award Value"`.

---

### KPI 6: **Split Tender Rate**
- **Purpose:** Percentage of award lines belonging to multi-row split tenders (`43.77%` unfiltered).
- **Step 6a — Helper Measure (`Split Tender Lines`):**
```dax
Split Tender Lines =
CALCULATE (
    COUNTROWS ( GeBIZ_Procurement ),
    GeBIZ_Procurement[is_split_tender] = TRUE ()
)
```
- **Step 6b — KPI Measure (`Split Tender Rate`):**
```dax
Split Tender Rate =
DIVIDE ( [Split Tender Lines], [Total Award Lines], 0 )
```
- **Format String:** `0.00%`
- **Power BI Visual:** Card (new) -> Fields: `[Split Tender Rate]` | Label: `"Split Tender Rate"`.

---

## Page 3 (`Performance`) — Top 3 KPI Cards

### KPI 7: **Unique Suppliers**
- **Purpose:** Counts distinct standardized winning suppliers, excluding `"UNKNOWN"` rows (`6,146` valid named suppliers; `6,147` including `"UNKNOWN"`).
- **Measure Name:** `Unique Suppliers`
- **DAX Formula:**
```dax
Unique Suppliers =
CALCULATE (
    DISTINCTCOUNT ( GeBIZ_Procurement[supplier_name_clean] ),
    GeBIZ_Procurement[Is Unknown Supplier] = FALSE ()
)
```
- **Format String:** `#,##0`
- **Power BI Visual:** Card (new) on Page 3 -> Fields: `[Unique Suppliers]` | Label: `"Unique Suppliers"`.

---

### KPI 8: **Unique Agencies**
- **Purpose:** Counts distinct Singapore government agencies (`113` unfiltered).
- **Measure Name:** `Unique Agencies`
- **DAX Formula:**
```dax
Unique Agencies =
DISTINCTCOUNT ( GeBIZ_Procurement[agency] )
```
- **Format String:** `#,##0`
- **Power BI Visual:** Card (new) on Page 3 -> Fields: `[Unique Agencies]` | Label: `"Unique Agencies"`.

---

### KPI 9: **Zero-Award Lines**
- **Purpose:** Counts award lines with `awarded_amt = 0` (`643` unfiltered, `3.48%`).
- **Measure Name:** `Zero-Award Lines`
- **DAX Formula:**
```dax
Zero-Award Lines =
CALCULATE (
    COUNTROWS ( GeBIZ_Procurement ),
    GeBIZ_Procurement[is_zero_award] = TRUE ()
)
```
- **Format String:** `#,##0`
- **Optional Rate Measure (`Zero-Award Rate`):**
```dax
Zero-Award Rate =
DIVIDE ( [Zero-Award Lines], [Total Award Lines], 0 )
```
- **Format String:** `0.00%`
- **Power BI Visual:** Card (new) on Page 3 -> Fields: `[Zero-Award Lines]` | Label: `"Zero-Award Lines"`.
