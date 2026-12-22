# Singapore Government Procurement (GeBIZ) Dashboard

Interactive **Streamlit** executive dashboard replicating a soft-pastel Power BI design style for **Singapore Government Procurement via GeBIZ (FY2021–FY2025)**, accompanied by a full end-to-end project report, step-by-step **Power BI DAX formulas**, and a **Color & Font Style Guide**.

> **Full End-to-End Project Report:** See **[REPORT.md](REPORT.md)** for the complete story from raw data understanding, cleaning, and EDA to Power BI calculated columns, DAX measures, and strategic findings.

---

## Project Structure

```text
├── README.md                                   # Project overview & quick start
├── REPORT.md                                   # Complete story-format project report (start to end)
├── app.py                                      # 3-page Power BI-styled Streamlit dashboard
├── requirements.txt                            # Python dependencies
├── .streamlit/config.toml                      # Pastel light theme configuration
├── sg_government_procurement_gebiz_cleaned.csv # Cleaned GeBIZ dataset (18,464 rows × 17 cols)
├── singapore-government-procurement.ipynb      # Data cleaning, feature engineering & EDA notebook
├── formula/                                    # Step-by-step Power BI DAX & data model guide
│   ├── 00_Data_Model_and_Setup.md
│   ├── 01_Calculated_Columns.md
│   ├── 02_KPI_Cards_Formulas.md
│   ├── 03_Page1_Overview_Charts.md
│   ├── 04_Page2_Agency_Supplier_Charts.md
│   └── 05_Page3_Performance_Trends_Charts.md
└── colors_and_fonts/                           # Color hex codes, font compatibility & Power BI theme
    ├── color_palette.md
    ├── fonts_and_powerbi_compatibility.md
    └── powerbi_theme.json
```

---

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Dashboard Pages

1. **Overview:** 6 KPI cards (`Total Tenders`, `Total Award Lines`, `Total Awarded Spend`, `Avg Award Value`, `Median Award Value`, `Split Tender Rate`), Category & Status donuts, Top 5 Agencies bar charts, and Top 8 Agencies dual-series area chart.
2. **Agency & Supplier:** Tender Structure donut, 6 Category filter pills, `Procurement Award Details` table, `Top 12 Suppliers by Awarded Spend` bubble chart, and `Total Spend vs Mega (>5M) Spend by Top 8 Agencies` dual-line chart.
3. **Performance:** 3 KPI cards (`Unique Suppliers`, `Unique Agencies`, `Zero-Award Lines`), Year & Month stacked bar, Award Day stacked bar, 100% FY × Category spend share bar, Quarter × Category grouped columns, and IT & Digital / Works & Infra FY breakdown pies.
