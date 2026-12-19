# Step 1 — Calculated Columns to Create in `GeBIZ_Procurement`

Your cleaned CSV (`sg_government_procurement_gebiz_cleaned.csv`) already contains **17 columns**. In your Jupyter Notebook (`singapore-government-procurement.ipynb`, Section 2: *Feature Engineering for Dashboarding*), you engineered additional columns for dashboarding.

Create the following **Calculated Columns** on table **`GeBIZ_Procurement`** (**Table tools** -> **New column**) in the exact order below. Each entry states **why it is needed** and **which exact slicers/charts use it**.

---

## Column 1: `Procurement Category`
Classifies `tender_description` into 6 procurement categories in the exact priority order defined in your notebook (`IT & Digital` -> `Works, Infra & Maintenance` -> `Advisory, Audit & Research` -> `Healthcare & Medical` -> `General Supplies & Services` -> `Other / Unclassified`).

```dax
Procurement Category =
VAR DescUp = UPPER ( GeBIZ_Procurement[tender_description] )
RETURN
SWITCH (
    TRUE (),
    CONTAINSSTRING ( DescUp, "SOFTWARE" ) || CONTAINSSTRING ( DescUp, "SYSTEM" )
        || CONTAINSSTRING ( DescUp, "IT" ) || CONTAINSSTRING ( DescUp, "CLOUD" )
        || CONTAINSSTRING ( DescUp, "CYBER" ) || CONTAINSSTRING ( DescUp, "DATA" )
        || CONTAINSSTRING ( DescUp, "NETWORK" ) || CONTAINSSTRING ( DescUp, "ICT" )
        || CONTAINSSTRING ( DescUp, "APPLICATION" ) || CONTAINSSTRING ( DescUp, "DIGITAL" ),
        "IT & Digital",
    CONTAINSSTRING ( DescUp, "CONSTRUCTION" ) || CONTAINSSTRING ( DescUp, "BUILDING" )
        || CONTAINSSTRING ( DescUp, "WORKS" ) || CONTAINSSTRING ( DescUp, "RENOVATION" )
        || CONTAINSSTRING ( DescUp, "MAINTENANCE" ) || CONTAINSSTRING ( DescUp, "REPAIR" )
        || CONTAINSSTRING ( DescUp, "FACILITY" ) || CONTAINSSTRING ( DescUp, "INFRASTRUCTURE" ),
        "Works, Infra & Maintenance",
    CONTAINSSTRING ( DescUp, "CONSULT" ) || CONTAINSSTRING ( DescUp, "ADVISORY" )
        || CONTAINSSTRING ( DescUp, "AUDIT" ) || CONTAINSSTRING ( DescUp, "RESEARCH" )
        || CONTAINSSTRING ( DescUp, "STUDY" ) || CONTAINSSTRING ( DescUp, "REVIEW" )
        || CONTAINSSTRING ( DescUp, "ASSESSMENT" ) || CONTAINSSTRING ( DescUp, "TRAINING" ),
        "Advisory, Audit & Research",
    CONTAINSSTRING ( DescUp, "MEDICAL" ) || CONTAINSSTRING ( DescUp, "HEALTH" )
        || CONTAINSSTRING ( DescUp, "CLINIC" ) || CONTAINSSTRING ( DescUp, "HOSPITAL" )
        || CONTAINSSTRING ( DescUp, "PHARM" ) || CONTAINSSTRING ( DescUp, "LAB" )
        || CONTAINSSTRING ( DescUp, "DIAGNOSTIC" ),
        "Healthcare & Medical",
    CONTAINSSTRING ( DescUp, "SUPPLY" ) || CONTAINSSTRING ( DescUp, "DELIVERY" )
        || CONTAINSSTRING ( DescUp, "PURCHASE" ) || CONTAINSSTRING ( DescUp, "EQUIPMENT" )
        || CONTAINSSTRING ( DescUp, "PROVISION" ) || CONTAINSSTRING ( DescUp, "RENTAL" )
        || CONTAINSSTRING ( DescUp, "LEASE" ) || CONTAINSSTRING ( DescUp, "SERVICE" ),
        "General Supplies & Services",
    "Other / Unclassified"
)
```
- **Used in:**
  - Page 1 Donut Chart: *Spend by Procurement Category*
  - Page 2 Tile Slicer: *Category Filter Pills*
  - Page 2 Table: *Procurement Award Details*
  - Page 3 100% Stacked Bar Chart: *Spend Share (%) by Financial Year & Procurement Category*
  - Page 3 Clustered Column Chart: *Awarded Spend by Quarter & Procurement Category*

> **Note:** In Python `regex=True`, `IT` matches substring `IT` (e.g. `SECURITY`, `FACILITIES`). `CONTAINSSTRING` in DAX performs the same case-insensitive substring check.

---

## Column 2: `Contract Tier`
Buckets `awarded_amt` into the 5 contract tiers from your notebook.

```dax
Contract Tier =
VAR Amt = GeBIZ_Procurement[awarded_amt]
RETURN
SWITCH (
    TRUE (),
    Amt <= 0, "Zero / No Award",
    Amt <= 50000, "Small (<=50K)",
    Amt <= 500000, "Medium (50K-500K)",
    Amt <= 5000000, "Large (500K-5M)",
    "Mega (>5M)"
)
```
- **Used in:**
  - Left Sidebar Slicer: *Contract Tier Checkboxes*
  - Page 2 Table: *Procurement Award Details*

---

## Column 3: `Contract Tier Sort`
Ensures `Contract Tier` sorts logically from `Zero / No Award` to `Mega (>5M)` instead of alphabetically.

```dax
Contract Tier Sort =
VAR Amt = GeBIZ_Procurement[awarded_amt]
RETURN
SWITCH (
    TRUE (),
    Amt <= 0, 1,
    Amt <= 50000, 2,
    Amt <= 500000, 3,
    Amt <= 5000000, 4,
    5
)
```
- **Action:** Select `Contract Tier` -> **Column tools** -> **Sort by column** -> `Contract Tier Sort`.

---

## Column 4: `Contract Scale Group`
Groups the 5 contract tiers into **3 clean levels** (`Low (<=50K)`, `Medium (50K-500K)`, `High (>500K)`) to match the 3-color stacked bar style (`High / Low / Medium`) on Page 3.

```dax
Contract Scale Group =
VAR Amt = GeBIZ_Procurement[awarded_amt]
RETURN
SWITCH (
    TRUE (),
    Amt <= 50000, "Low (<=50K)",
    Amt <= 500000, "Medium (50K-500K)",
    "High (>500K)"
)
```
- **Used in:**
  - Page 3 Stacked Column Chart: *Total Award Lines by Year and Month* (Legend)
  - Page 3 Stacked Column Chart: *Total Award Lines by Award Day* (Legend)

---

## Column 5: `Contract Scale Group Sort`
```dax
Contract Scale Group Sort =
VAR Amt = GeBIZ_Procurement[awarded_amt]
RETURN
SWITCH (
    TRUE (),
    Amt <= 50000, 1,
    Amt <= 500000, 2,
    3
)
```
- **Action:** Select `Contract Scale Group` -> **Sort by column** -> `Contract Scale Group Sort`.

---

## Column 6: `Tender Total Amt`
Sums `awarded_amt` across all lines sharing the same `tender_no` (from notebook Section 2).

```dax
Tender Total Amt =
CALCULATE (
    SUM ( GeBIZ_Procurement[awarded_amt] ),
    ALLEXCEPT ( GeBIZ_Procurement, GeBIZ_Procurement[tender_no] )
)
```
- **Used in:** Page 2 Table (optional detail column) & `Line Share of Tender` calculation.

---

## Column 7: `Line Share of Tender`
Calculates each award row's fraction of its parent tender's total value.

```dax
Line Share of Tender =
IF (
    GeBIZ_Procurement[Tender Total Amt] > 0,
    DIVIDE ( GeBIZ_Procurement[awarded_amt], GeBIZ_Procurement[Tender Total Amt], 0 ),
    0
)
```
- **Format:** Percentage (`0.0%`).

---

## Column 8: `Tender Structure`
Turns the boolean `is_split_tender` column into readable labels (`Split Tender` vs `Single-Line Tender`) for the Page 2 Donut Chart.

```dax
Tender Structure =
IF ( GeBIZ_Procurement[is_split_tender] = TRUE (), "Split Tender", "Single-Line Tender" )
```
- **Used in:** Page 2 Donut Chart: *Award Lines by Tender Structure* (Legend).

---

## Column 9: `Is No Award Status`
```dax
Is No Award Status =
CONTAINSSTRING ( GeBIZ_Procurement[tender_detail_status], "No Supplier" )
```
- **Used in:** Outcome filtering and Zero-Award diagnostics.

---

## Column 10: `Is Unknown Supplier`
```dax
Is Unknown Supplier =
VAR Sup = UPPER ( TRIM ( GeBIZ_Procurement[supplier_name_clean] ) )
RETURN
Sup = "UNKNOWN" || Sup = ""
```
- **Used in:** Page 2 *Top Suppliers* Bubble/Scatter Chart and `Unique Suppliers` KPI (to exclude `"UNKNOWN"` rows just like the notebook does).

---

## Column 11: `Log10 Awarded Amt`
```dax
Log10 Awarded Amt =
LOG10 ( MAX ( GeBIZ_Procurement[awarded_amt], 1 ) )
```
- **Used in:** Statistical distribution / Boxplot analysis.

---

## Column 12: `Award Day Name`
Extracts the weekday name (`Monday`..`Sunday`) from `award_date` to power the Page 3 *Total Award Lines by Award Day* stacked bar chart.

```dax
Award Day Name =
FORMAT ( GeBIZ_Procurement[award_date], "dddd" )
```
- **Used in:** Page 3 Stacked Column Chart: *Total Award Lines by Award Day* (X-Axis).

---

## Column 13: `Award Day Sort`
```dax
Award Day Sort =
WEEKDAY ( GeBIZ_Procurement[award_date], 2 )
```
- **Action:** Select `Award Day Name` -> **Sort by column** -> `Award Day Sort`.

---

## Column 14: `Award Month Year` & Column 15: `Award Month Year Sort`
Used on the Page 3 *Total Award Lines by Year and Month* stacked column chart (creating a clean hierarchical X-axis by Year then Month).

```dax
Award Month Name Full =
FORMAT ( GeBIZ_Procurement[award_date], "MMMM" )
```
```dax
Award Month Year Sort =
GeBIZ_Procurement[award_year] * 100 + GeBIZ_Procurement[award_month]
```
- **Action:** Select `Award Month Name Full` -> **Sort by column** -> `GeBIZ_Procurement[award_month]`.
- **Used in:** Page 3 Stacked Column Chart: *Total Award Lines by Year and Month* (X-Axis hierarchy: `award_year` -> `Award Month Name Full`).
