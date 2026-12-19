# Fonts & Power BI Compatibility Guide

This document lists every font used in the dashboard and confirms its **native availability in Microsoft Power BI Desktop and Power BI Service** so you can build the exact same look in Power BI without custom font installation issues.

---

## 1. Selected Font Stack & Power BI Native Availability

| Role in Dashboard | Selected Font | Power BI Native Status | CSS Equivalent in Streamlit |
|---|---|---|---|
| **Dashboard Main Title** | **`Segoe UI Bold`** (`Segoe UI`, Bold, 20pt) | **Natively Built-in** (Default Power BI font) | `'Segoe UI', Arial, sans-serif` (700 weight) |
| **KPI Card Big Numbers** | **`DIN`** (or **`Segoe UI Semibold`**, 24–28pt) | **Natively Built-in** (Included in Power BI's standard Font Family dropdown) | `'DIN Alternate', 'Segoe UI', Arial, sans-serif` (700 weight) |
| **KPI Card Labels** | **`Segoe UI`** (Regular, 10–11pt) | **Natively Built-in** | `'Segoe UI', Arial, sans-serif` (400 weight) |
| **Chart Titles** | **`Segoe UI Semibold`** (12–13pt) | **Natively Built-in** | `'Segoe UI', Arial, sans-serif` (600 weight) |
| **Axis Labels, Data Labels & Legends** | **`Segoe UI`** (Regular, 9–10pt) | **Natively Built-in** | `'Segoe UI', Arial, sans-serif` (400 weight) |
| **Sidebar Buttons, Slicers & Tables** | **`Segoe UI`** (Regular / Semibold, 9.5–10.5pt) | **Natively Built-in** | `'Segoe UI', Arial, sans-serif` |

---

## 2. Why `Segoe UI` and `DIN` Were Chosen (Power BI Compatibility Check)

1. **100% Native in Power BI Desktop & Service:**
   - Power BI Desktop only includes a fixed set of built-in fonts in its formatting pane dropdown:
     `Arial`, `Arial Black`, `Arial Unicode MS`, `Calibri`, `Cambria`, `Cambria Math`, `Candara`, `Comic Sans MS`, `Consolas`, `Constantia`, `Corbel`, `Courier New`, `DIN`, `Georgia`, `Lucida Sans Unicode`, `Segoe (Bold)`, `Segoe UI`, `Segoe UI Light`, `Segoe UI Semibold`, `Symbol`, `Tahoma`, `Times New Roman`, `Trebuchet MS`, `Verdana`, `Wingdings`.
   - Popular web fonts like *DM Sans*, *Inter*, *Poppins*, or *Roboto* are **NOT** natively available in Power BI Desktop's dropdown and require editing a JSON theme plus installing the font on every viewer's machine.
2. **`Segoe UI` Matches the Reference Screenshots:**
   - The clean geometric sans-serif labels, sidebar pills (`Overview`, `Content Analysis`, `Performance`), and chart titles in your 3 reference screenshots use **`Segoe UI`** / **`Segoe UI Semibold`**.
3. **`DIN` for KPI Values:**
   - `DIN` is built into Power BI specifically for Callout / KPI card numbers (`5590`, `5bn`, `645M`, `15.28%`) because of its crisp, narrow, high-legibility numerals.
   - If you prefer a single uniform font across the entire report, **`Segoe UI Semibold`** or **`Segoe UI Bold`** is also natively available and looks almost identical.

---

## 3. Recommended Font Sizes in Power BI Desktop

| Element | Font Family | Size | Color |
|---|---|---|---|
| Report Title | `Segoe UI` (Bold) | `20 pt` | `#1F242D` |
| KPI Callout Value | `DIN` (or `Segoe UI Bold`) | `24 pt` | `#1F242D` |
| KPI Category Label | `Segoe UI` | `10 pt` | `#6B7280` |
| Visual Header / Chart Title | `Segoe UI Semibold` | `12 pt` | `#1F242D` |
| Axis Titles & Tick Labels | `Segoe UI` | `9 pt` | `#6B7280` |
| Data Labels (Bars / Lines / Donuts) | `Segoe UI` | `9 pt` | `#374151` (or `#FFFFFF` inside 100% stacked bar) |
| Legend Text | `Segoe UI` | `9.5 pt` | `#6B7280` |
| Slicer Items & Nav Buttons | `Segoe UI` | `10 pt` | `#374151` |
| Table Headers | `Segoe UI Semibold` | `10 pt` | `#1F242D` |
| Table Values | `Segoe UI` | `9.5 pt` | `#374151` |
