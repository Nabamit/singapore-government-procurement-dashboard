# Color Palette Reference — Singapore Government Procurement Dashboard

This color system replicates the **soft pastel blush-lavender executive Power BI aesthetic** shown in the reference screenshots (`Overview`, `Content Analysis`, and `Performance`), adapted for the **Singapore Government Procurement (GeBIZ, FY2021–FY2025)** dataset.

---

## 1. Canvas, Surface & Structural Colors

| Color Name | Hex Code | RGB | Power BI / Streamlit Usage |
|---|---|---|---|
| **Blush Rose Canvas** | `#FDF6F8` | `rgb(253, 246, 248)` | Main report page background / canvas wallpaper |
| **Pure White Card** | `#FFFFFF` | `rgb(255, 255, 255)` | KPI cards, chart containers, left navigation rail, data table background |
| **Soft Lavender Shadow** | `#EAE0EA` | `rgba(125, 95, 120, 0.12)` | Subtle card drop-shadow / border glow around white containers |
| **Card Hairline Border** | `#F1E8EE` | `rgb(241, 232, 238)` | Ultra-light 1px divider & card edge definition |

---

## 2. Typography & Text Colors

| Color Name | Hex Code | RGB | Power BI / Streamlit Usage |
|---|---|---|---|
| **Charcoal Ink** | `#1F242D` | `rgb(31, 36, 45)` | Dashboard main header (`SINGAPORE GOVERNMENT PROCUREMENT ANALYSIS`), KPI big numbers, chart titles |
| **Cool Slate Gray** | `#6B7280` | `rgb(107, 114, 128)` | KPI subtitle labels, axis tick labels, secondary captions, legend text |
| **Deep Slate Body** | `#374151` | `rgb(55, 65, 81)` | Table cell values, donut external callout labels, sidebar slicer text |
| **Muted Mist Gray** | `#9CA3AF` | `rgb(156, 163, 175)` | Subtle gridlines (dotted), help `?` icon ring |

---

## 3. Navigation Rail, Slicers & Interactive Controls

| Color Name | Hex Code | RGB | Power BI / Streamlit Usage |
|---|---|---|---|
| **Active Lilac Pill** | `#DFD3EC` | `rgb(223, 211, 236)` | Selected page navigation pill (`Overview`, `Agency & Supplier`, `Performance`) |
| **Soft Lavender Pill** | `#ECE5F4` | `rgb(236, 229, 244)` | Inactive page pills, `Clear Filter` button background, hover state |
| **Pale Lilac Slicer Fill** | `#F5F1FA` | `rgb(245, 241, 250)` | Financial Year tile buttons (`FY2021`–`FY2025`), Quarter/Agency dropdown box, Contract Tier checkbox panel, Page 2 Category filter pills |
| **Lavender Border** | `#C8BBE0` | `rgb(200, 187, 224)` | Border around Year buttons, Category filter buttons, and active toggle states |
| **Onyx Navy Badge** | `#161B26` | `rgb(22, 27, 38)` | Top-left brand emblem box (`GeBIZ SG`) |
| **Singapore Red Accent** | `#EF3340` | `rgb(239, 51, 64)` | Subtle Singapore badge dot / brand highlight inside top-left emblem |
| **LinkedIn / Info Blue** | `#0A66C2` | `rgb(10, 102, 194)` | Bottom-left rail circular link badge |

---

## 4. Data Visualization Pastel Series Palette

These colors map directly to the series shown across the three reference screenshots:

| Order | Color Name | Hex Code | RGB | Primary Chart Role |
|---|---|---|---|---|
| **1** | **Rose Highlight Pink** | `#F9A0BA` | `rgb(249, 160, 186)` | Rank #1 bar in Top Agencies horizontal bars; Split-Tender donut slice |
| **2** | **Sakura Pastel Pink** | `#F5C6D6` | `rgb(245, 198, 214)` | Secondary bars in horizontal bar charts; `Medium` tier in stacked bars; `Customer Story` / `IT & Digital` slice & line |
| **3** | **Powder Sky Blue** | `#98C8F5` | `rgb(152, 200, 245)` | Donut slice #2; Dual-line primary series (`Total Awarded Spend`); `Low / Small` tier in stacked bars; `Works & Infra` column |
| **4** | **Pastel Lilac Purple** | `#C8B0E2` | `rgb(200, 176, 226)` | Donut slice #3; Area chart series #2 (`Total Spend`); `High / Large & Mega` top stacked bar tier |
| **5** | **Seafoam Mint** | `#A8DADC` | `rgb(168, 218, 220)` | Donut `Single-Line Tender` (82% / 56% style); Area chart series #1 (`Avg Award Value`); `Advisory & Audit` / `Event` bar |
| **6** | **Cornflower Periwinkle** | `#89B4E8` | `rgb(137, 180, 232)` | Donut slice #4 (`General Supplies`); Pie chart slice (`FY2023`) |
| **7** | **Sage Mist Green** | `#BEE0CE` | `rgb(190, 224, 206)` | Donut slice #5 (`Healthcare & Medical`); Pie chart slice (`FY2024`) |
| **8** | **Ice Periwinkle Mist** | `#C7D6F7` | `rgb(199, 214, 247)` | Donut slice #6 (`Other / Unclassified`); Pie chart slice (`FY2025`) |
| **9** | **Warm Apricot Peach** | `#E6B3A8` | `rgb(230, 179, 168)` | 5th category in 100% stacked bar & grouped column chart (`Other / Unclassified` or `General Supplies`) |
| **10** | **Teal Frost** | `#9CD0D9` | `rgb(156, 208, 217)` | 6th category in donuts / dual pies |
| **11** | **Azure Bubble Blue** | `#2E90FA` | `rgb(46, 144, 250)` | Supplier concentration bubble chart (mirrors the vivid blue bubbles on Page 2's map visual) |
| **12** | **Soft Ocean Map Tint** | `#DCEBFF` | `rgb(220, 235, 255)` | Subtle backdrop tint for the Supplier Concentration Bubble visual on Page 2 |
