# Step 0 — Power BI Data Model & Workspace Setup

Before creating any Calculated Columns or DAX Measures, set up your Power BI data model cleanly using the cleaned dataset exported from your Jupyter Notebook (`sg_government_procurement_gebiz_cleaned.csv`).

---

## 1. Load the Dataset into Power BI Desktop

1. Open **Power BI Desktop** -> **Home** -> **Get data** -> **Text/CSV**.
2. Select `sg_government_procurement_gebiz_cleaned.csv` (`18,464` rows × `17` columns).
3. Click **Transform Data** to open Power Query Editor and verify these column data types:
   - `tender_no`: Text
   - `tender_description`: Text
   - `agency`: Text
   - `award_date`: Date (`YYYY-MM-DD`)
   - `tender_detail_status`: Text
   - `supplier_name`: Text
   - `awarded_amt`: Fixed Decimal Number / Decimal Number
   - `is_zero_award`: True/False (`Boolean`)
   - `tender_line_count`: Whole Number
   - `is_split_tender`: True/False (`Boolean`)
   - `award_year`: Whole Number
   - `award_month`: Whole Number
   - `award_month_name`: Text
   - `award_quarter`: Text
   - `fy_start_year`: Whole Number
   - `financial_year`: Text
   - `supplier_name_clean`: Text
4. Rename the query/table to **`GeBIZ_Procurement`**.
5. Click **Close & Apply**.

---

## 2. Create a Dedicated Measures Table (`_Measures`)

Keeping all DAX measures inside a dedicated folder/table prevents cluttering your dataset columns:

1. Go to **Home** -> **Enter data**.
2. Name the table **`_Measures`** and click **Load**.
3. Create every DAX measure listed in files `02` through `05` inside `_Measures` (once at least one measure is added, you can hide `Column1` in `_Measures` so Power BI turns `_Measures` into a clean Calculator icon folder at the top of the Data pane).

---

## 3. Create a Calendar Table (`Dim_Date`) (Recommended for Time Intelligence)

Go to **Modeling** -> **New table** and paste:

```dax
Dim_Date =
ADDCOLUMNS (
    CALENDAR ( MIN ( GeBIZ_Procurement[award_date] ), MAX ( GeBIZ_Procurement[award_date] ) ),
    "Year", YEAR ( [Date] ),
    "Month Number", MONTH ( [Date] ),
    "Month Name", FORMAT ( [Date], "MMMM" ),
    "Month Short", FORMAT ( [Date], "MMM" ),
    "Quarter", "Q" & QUARTER ( [Date] ),
    "Day Name", FORMAT ( [Date], "dddd" ),
    "Day Sort", WEEKDAY ( [Date], 2 ),
    "YearMonth", FORMAT ( [Date], "YYYY-MM" ),
    "Financial Year",
        "FY" & IF ( MONTH ( [Date] ) >= 4, YEAR ( [Date] ), YEAR ( [Date] ) - 1 )
)
```

### Relationship to Create:
- Go to **Model view** and drag `Dim_Date[Date]` -> `GeBIZ_Procurement[award_date]` (**One-to-Many**, Single direction).
- In **Data view**, select `Dim_Date[Month Name]` -> **Sort by column** -> `Dim_Date[Month Number]`.
- Select `Dim_Date[Day Name]` -> **Sort by column** -> `Dim_Date[Day Sort]`.

> **Note:** In the formula guides (`01`–`05`), all date parts are also available directly on `GeBIZ_Procurement` so every DAX formula works whether you use `GeBIZ_Procurement` alone or with `Dim_Date`.

---

## 4. Order of Creation Checklist

1. **Step 1 (`01_Calculated_Columns.md`)**: Add the Engineered Calculated Columns to `GeBIZ_Procurement` (reproducing the notebook's Phase 2 Feature Engineering).
2. **Step 2 (`02_KPI_Cards_Formulas.md`)**: Add the 9 KPI card measures step by step into `_Measures`.
3. **Step 3 (`03_Page1_Overview_Charts.md`)**: Build Page 1 (`Overview`) visuals and their exact measures.
4. **Step 4 (`04_Page2_Agency_Supplier_Charts.md`)**: Build Page 2 (`Agency & Supplier`) visuals, table, and category pill slicers.
5. **Step 5 (`05_Page3_Performance_Trends_Charts.md`)**: Build Page 3 (`Performance`) visuals and category-specific pie measures.
6. **Step 6 (`colors_and_fonts/powerbi_theme.json`)**: Import the JSON theme via **View** -> **Themes** -> **Browse for themes**.
