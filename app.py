import os
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st

# -----------------------------------------------------------------------------
# Page Config
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Singapore Government Procurement Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# Color Palette (documented in colors_and_fonts/color_palette.md)
# -----------------------------------------------------------------------------
COLORS = {
    "canvas_bg": "#FDF6F8",
    "card_bg": "#FFFFFF",
    "card_border": "#F1E8EE",
    "text_primary": "#1F242D",
    "text_secondary": "#6B7280",
    "text_body": "#374151",
    "grid_line": "#EDE6EC",
    "pill_active": "#DFD3EC",
    "pill_inactive": "#ECE5F4",
    "slicer_fill": "#F5F1FA",
    "slicer_border": "#C8BBE0",
    "rose_highlight": "#F9A0BA",
    "sakura_pink": "#F5C6D6",
    "sky_blue": "#98C8F5",
    "pastel_lilac": "#C8B0E2",
    "seafoam_mint": "#A8DADC",
    "periwinkle": "#89B4E8",
    "sage_mint": "#BEE0CE",
    "ice_periwinkle": "#C7D6F7",
    "warm_apricot": "#E6B3A8",
    "teal_frost": "#9CD0D9",
    "azure_bubble": "#2E90FA",
    "map_tint": "#EBF3FF",
}

CATEGORY_COLORS = {
    "IT & Digital": COLORS["sakura_pink"],
    "Works, Infra & Maintenance": COLORS["sky_blue"],
    "Other / Unclassified": COLORS["pastel_lilac"],
    "General Supplies & Services": COLORS["seafoam_mint"],
    "Advisory, Audit & Research": COLORS["warm_apricot"],
    "Healthcare & Medical": COLORS["sage_mint"],
}

DONUT_CATEGORY_COLORS = {
    "IT & Digital": COLORS["rose_highlight"],
    "Works, Infra & Maintenance": COLORS["sky_blue"],
    "Other / Unclassified": COLORS["pastel_lilac"],
    "General Supplies & Services": COLORS["periwinkle"],
    "Healthcare & Medical": COLORS["sage_mint"],
    "Advisory, Audit & Research": COLORS["ice_periwinkle"],
}

SCALE_GROUP_COLORS = {
    "Low (<=50K)": COLORS["sky_blue"],
    "Medium (50K-500K)": COLORS["sakura_pink"],
    "High (>500K)": COLORS["pastel_lilac"],
}

TIER_ORDER = [
    "Mega (>5M)",
    "Large (500K-5M)",
    "Medium (50K-500K)",
    "Small (<=50K)",
    "Zero / No Award",
]

CATEGORY_SHORT = {
    "IT & Digital": "IT & Digital",
    "Works, Infra & Maintenance": "Works & Infra",
    "General Supplies & Services": "General Supplies",
    "Advisory, Audit & Research": "Advisory & Audit",
    "Healthcare & Medical": "Healthcare",
    "Other / Unclassified": "Other",
}

FONT_FAMILY = "Segoe UI, Arial, sans-serif"

# -----------------------------------------------------------------------------
# Global CSS — Power BI Pastel Executive Aesthetic
# -----------------------------------------------------------------------------
st.markdown(
    f"""
    <style>
    /* Hide default Streamlit chrome */
    #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"] {{
        visibility: hidden;
        height: 0px;
    }}
    [data-testid="stSidebarCollapsedControl"] {{
        display: none;
    }}

    /* Main canvas background */
    .stApp {{
        background-color: {COLORS["canvas_bg"]};
        font-family: {FONT_FAMILY};
        color: {COLORS["text_primary"]};
    }}

    .block-container {{
        padding-top: 1.05rem !important;
        padding-bottom: 1.25rem !important;
        padding-left: 1.35rem !important;
        padding-right: 1.35rem !important;
        max-width: 100% !important;
    }}

    /* White floating cards via st.container(border=True, key=...) */
    [class*="st-key-card_"],
    .st-key-left_rail {{
        background-color: {COLORS["card_bg"]} !important;
        border: 1px solid {COLORS["card_border"]} !important;
        border-radius: 16px !important;
        box-shadow: 0 4px 16px rgba(125, 95, 120, 0.08) !important;
        padding: 0.75rem 0.9rem !important;
    }}

    .st-key-left_rail {{
        padding: 1rem 0.75rem !important;
        border-radius: 18px !important;
    }}

    /* KPI Card compact padding */
    [class*="st-key-card_kpi_"] {{
        padding: 0.65rem 0.5rem !important;
        border-radius: 14px !important;
    }}

    /* Dashboard Header */
    .dash-title {{
        font-family: {FONT_FAMILY};
        font-size: 1.55rem;
        font-weight: 800;
        color: {COLORS["text_primary"]};
        letter-spacing: 0.02em;
        margin: 0 0 0.55rem 0.15rem;
        line-height: 1.15;
    }}

    .card-title {{
        font-family: {FONT_FAMILY};
        font-size: 0.95rem;
        font-weight: 600;
        color: {COLORS["text_primary"]};
        text-align: center;
        margin-bottom: 0.2rem;
    }}

    .kpi-value {{
        font-family: 'DIN Alternate', 'Segoe UI', Arial, sans-serif;
        font-size: 1.72rem;
        font-weight: 700;
        color: {COLORS["text_primary"]};
        text-align: center;
        line-height: 1.15;
        margin-top: 0.1rem;
    }}

    .kpi-label {{
        font-family: {FONT_FAMILY};
        font-size: 0.78rem;
        font-weight: 500;
        color: {COLORS["text_secondary"]};
        text-align: center;
        margin-top: 0.25rem;
    }}

    /* Brand badge at top of left rail */
    .brand-badge {{
        background-color: #161B26;
        color: #FFFFFF;
        width: 58px;
        height: 58px;
        border-radius: 6px;
        margin: 0 auto 0.9rem auto;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 0.72rem;
        letter-spacing: 0.08em;
        line-height: 1.25;
        box-shadow: 0 3px 10px rgba(22, 27, 38, 0.18);
    }}
    .brand-dot {{
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background-color: #EF3340;
        margin-bottom: 3px;
    }}

    .rail-section-label {{
        font-size: 0.76rem;
        font-weight: 600;
        color: {COLORS["text_secondary"]};
        margin: 0.45rem 0 0.25rem 0.1rem;
    }}

    /* Navigation Pill Buttons */
    [class*="st-key-nav_"] button {{
        border-radius: 24px !important;
        font-family: {FONT_FAMILY} !important;
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        padding: 0.42rem 0.5rem !important;
        min-height: 40px !important;
        transition: all 0.18s ease !important;
        box-shadow: 0 2px 6px rgba(125, 95, 120, 0.08) !important;
    }}
    .st-key-nav_active button,
    [class*="st-key-nav_active_"] button {{
        background-color: {COLORS["pill_active"]} !important;
        color: {COLORS["text_primary"]} !important;
        border: 1.5px solid #B59FD3 !important;
    }}
    [class*="st-key-nav_inactive_"] button {{
        background-color: {COLORS["pill_inactive"]} !important;
        color: {COLORS["text_body"]} !important;
        border: 1px solid #E3DAF0 !important;
    }}
    [class*="st-key-nav_inactive_"] button:hover {{
        background-color: {COLORS["pill_active"]} !important;
        border-color: #C8BBE0 !important;
    }}

    /* Financial Year Tile Buttons */
    [class*="st-key-fy_"] button {{
        border-radius: 6px !important;
        font-family: {FONT_FAMILY} !important;
        font-size: 0.80rem !important;
        font-weight: 500 !important;
        padding: 0.28rem 0.4rem !important;
        min-height: 33px !important;
        transition: all 0.15s ease !important;
    }}
    [class*="st-key-fy_on_"] button {{
        background-color: {COLORS["pill_active"]} !important;
        color: {COLORS["text_primary"]} !important;
        border: 1.5px solid #9F88C4 !important;
        font-weight: 700 !important;
    }}
    [class*="st-key-fy_off_"] button {{
        background-color: {COLORS["slicer_fill"]} !important;
        color: {COLORS["text_body"]} !important;
        border: 1px solid {COLORS["slicer_border"]} !important;
    }}

    /* Page 2 Category Filter Pills */
    [class*="st-key-catpill_"] button {{
        border-radius: 6px !important;
        font-family: {FONT_FAMILY} !important;
        font-size: 0.80rem !important;
        padding: 0.35rem 0.4rem !important;
        min-height: 38px !important;
    }}
    [class*="st-key-catpill_on_"] button {{
        background-color: {COLORS["pill_active"]} !important;
        color: {COLORS["text_primary"]} !important;
        border: 1.5px solid #9F88C4 !important;
        font-weight: 700 !important;
    }}
    [class*="st-key-catpill_off_"] button {{
        background-color: {COLORS["slicer_fill"]} !important;
        color: {COLORS["text_body"]} !important;
        border: 1px solid {COLORS["slicer_border"]} !important;
        font-weight: 500 !important;
    }}

    /* Clear Filter Pill Button */
    .st-key-clear_btn button {{
        border-radius: 22px !important;
        background-color: {COLORS["pill_inactive"]} !important;
        color: {COLORS["text_body"]} !important;
        border: 1px solid {COLORS["slicer_border"]} !important;
        font-size: 0.80rem !important;
        font-weight: 600 !important;
        margin-top: 0.25rem !important;
    }}
    .st-key-clear_btn button:hover {{
        background-color: {COLORS["pill_active"]} !important;
    }}

    /* Lilac Selectbox & Checkbox Panel */
    .st-key-quarter_box [data-baseweb="select"] > div {{
        background-color: {COLORS["slicer_fill"]} !important;
        border: 1px solid {COLORS["slicer_border"]} !important;
        border-radius: 6px !important;
        font-size: 0.82rem !important;
    }}
    .st-key-tier_panel {{
        background-color: {COLORS["slicer_fill"]} !important;
        border: 1px solid #E5DDF1 !important;
        border-radius: 8px !important;
        padding: 0.45rem 0.55rem !important;
    }}
    .st-key-tier_panel label p {{
        font-size: 0.77rem !important;
        color: {COLORS["text_body"]} !important;
    }}

    /* Bottom info badge on left rail */
    .rail-footer-badge {{
        width: 34px;
        height: 34px;
        border-radius: 50%;
        background-color: #0A66C2;
        color: #FFFFFF;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 0.78rem;
        margin: 0.65rem auto 0.1rem auto;
        box-shadow: 0 2px 8px rgba(10, 102, 194, 0.25);
    }}

    /* Reduce vertical gap inside rail */
    .st-key-left_rail [data-testid="stVerticalBlock"] {{
        gap: 0.35rem !important;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# Data Loading & Feature Engineering (aligned with Jupyter Notebook)
# -----------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "sg_government_procurement_gebiz_cleaned.csv")
    df = pd.read_csv(csv_path)
    df["award_date"] = pd.to_datetime(df["award_date"], errors="coerce")

    # Feature engineering matching singapore-government-procurement.ipynb Section 2
    df["contract_tier"] = pd.cut(
        df["awarded_amt"],
        bins=[-1, 0, 50_000, 500_000, 5_000_000, np.inf],
        labels=[
            "Zero / No Award",
            "Small (<=50K)",
            "Medium (50K-500K)",
            "Large (500K-5M)",
            "Mega (>5M)",
        ],
    ).astype(str)

    df["contract_scale_group"] = np.where(
        df["awarded_amt"] <= 50_000,
        "Low (<=50K)",
        np.where(df["awarded_amt"] <= 500_000, "Medium (50K-500K)", "High (>500K)"),
    )

    df["tender_total_amt"] = df.groupby("tender_no")["awarded_amt"].transform("sum")
    df["line_share_of_tender"] = np.where(
        df["tender_total_amt"] > 0, df["awarded_amt"] / df["tender_total_amt"], 0.0
    )

    desc_up = df["tender_description"].astype(str).str.upper()
    conditions = [
        desc_up.str.contains(
            r"SOFTWARE|SYSTEM|IT|CLOUD|CYBER|DATA|NETWORK|ICT|APPLICATION|DIGITAL",
            regex=True,
        ),
        desc_up.str.contains(
            r"CONSTRUCTION|BUILDING|WORKS|RENOVATION|MAINTENANCE|REPAIR|FACILITY|INFRASTRUCTURE",
            regex=True,
        ),
        desc_up.str.contains(
            r"CONSULT|ADVISORY|AUDIT|RESEARCH|STUDY|REVIEW|ASSESSMENT|TRAINING",
            regex=True,
        ),
        desc_up.str.contains(
            r"MEDICAL|HEALTH|CLINIC|HOSPITAL|PHARM|LAB|DIAGNOSTIC", regex=True
        ),
        desc_up.str.contains(
            r"SUPPLY|DELIVERY|PURCHASE|EQUIPMENT|PROVISION|RENTAL|LEASE|SERVICE",
            regex=True,
        ),
    ]
    choices = [
        "IT & Digital",
        "Works, Infra & Maintenance",
        "Advisory, Audit & Research",
        "Healthcare & Medical",
        "General Supplies & Services",
    ]
    df["procurement_category"] = np.select(
        conditions, choices, default="Other / Unclassified"
    )
    df["is_no_award_status"] = (
        df["tender_detail_status"].astype(str).str.contains("No Supplier", case=False, na=False)
    )
    df["is_unknown_supplier"] = (
        df["supplier_name_clean"].astype(str).str.upper().isin(["UNKNOWN", ""])
    )
    df["tender_structure"] = np.where(
        df["is_split_tender"], "Split Tender", "Single-Line Tender"
    )
    df["award_day_name"] = df["award_date"].dt.day_name()
    df["award_month_full"] = df["award_date"].dt.strftime("%B")
    df["year_month_sort"] = df["award_year"] * 100 + df["award_month"]
    df["log10_awarded_amt"] = np.log10(df["awarded_amt"].clip(lower=1.0))

    return df


# -----------------------------------------------------------------------------
# Formatting & Chart Helpers
# -----------------------------------------------------------------------------
def fmt_sgd_compact(val: float, decimals: int = 2) -> str:
    if pd.isna(val):
        return "S$0"
    if val >= 1e9:
        return f"S${val / 1e9:.{decimals}f}B"
    if val >= 1e6:
        return f"S${val / 1e6:.{decimals}f}M"
    if val >= 1e3:
        return f"S${val / 1e3:.1f}K"
    return f"S${val:,.0f}"


def fmt_count_compact(val: float) -> str:
    if val >= 1e6:
        return f"{val / 1e6:.1f}M"
    if val >= 1e3:
        return f"{val / 1e3:.1f}K"
    return f"{val:,.0f}"


def shorten_label(text: str, max_len: int = 26) -> str:
    text = str(text)
    if len(text) <= max_len:
        return text
    return text[: max_len - 1].rstrip() + "…"


def render_kpi_card(key_name: str, value_str: str, label_str: str) -> None:
    with st.container(border=True, key=f"card_kpi_{key_name}"):
        st.markdown(
            f'<div class="kpi-value">{value_str}</div>'
            f'<div class="kpi-label">{label_str}</div>',
            unsafe_allow_html=True,
        )


def base_plotly_layout(fig: go.Figure, height: int = 265, margin=None) -> go.Figure:
    if margin is None:
        margin = dict(l=12, r=12, t=12, b=16)
    fig.update_layout(
        height=height,
        margin=margin,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT_FAMILY, color=COLORS["text_body"], size=11),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor=COLORS["slicer_border"],
            font=dict(family=FONT_FAMILY, color=COLORS["text_primary"], size=12),
        ),
    )
    return fig


# -----------------------------------------------------------------------------
# Session State Initialization
# -----------------------------------------------------------------------------
df_raw = load_data()
all_fys = sorted(df_raw["financial_year"].unique().tolist())

if "page" not in st.session_state:
    st.session_state.page = "Overview"
if "selected_fys" not in st.session_state:
    st.session_state.selected_fys = []
if "selected_quarter" not in st.session_state:
    st.session_state.selected_quarter = "All"
if "selected_tiers" not in st.session_state:
    st.session_state.selected_tiers = {t: False for t in TIER_ORDER}
if "selected_category_p2" not in st.session_state:
    st.session_state.selected_category_p2 = "All"


def clear_all_filters() -> None:
    st.session_state.selected_fys = []
    st.session_state.selected_quarter = "All"
    st.session_state.selected_tiers = {t: False for t in TIER_ORDER}
    st.session_state.selected_category_p2 = "All"
    st.session_state.quarter_select = "All"
    for t in TIER_ORDER:
        st.session_state[f"chk_tier_{t}"] = False


# -----------------------------------------------------------------------------
# Main Two-Column Layout: Left Floating Rail + Main Report Canvas
# -----------------------------------------------------------------------------
col_rail, col_main = st.columns([1.35, 8.65], gap="medium")

with col_rail:
    with st.container(border=True, key="left_rail"):
        # Top Brand Emblem
        st.markdown(
            """
            <div class="brand-badge">
                <div class="brand-dot"></div>
                <div>GeBIZ</div>
                <div style="font-size:0.60rem; opacity:0.85;">SG DATA</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # 3 Page Navigation Pills
        pages = [
            ("Overview", "Overview"),
            ("Agency & Supplier", "Agency &\nSupplier"),
            ("Performance", "Performance"),
        ]
        for page_id, btn_label in pages:
            state_cls = "active" if st.session_state.page == page_id else "inactive"
            with st.container(key=f"nav_{state_cls}_{page_id.replace(' ', '_')}"):
                if st.button(btn_label, key=f"btn_nav_{page_id}", width="stretch"):
                    st.session_state.page = page_id
                    st.rerun()

        st.markdown('<div style="height:4px;"></div>', unsafe_allow_html=True)

        # Financial Year Tile Buttons
        for fy in all_fys:
            is_on = fy in st.session_state.selected_fys
            fy_cls = "on" if is_on else "off"
            with st.container(key=f"fy_{fy_cls}_{fy}"):
                if st.button(fy, key=f"btn_fy_{fy}", width="stretch"):
                    if is_on:
                        st.session_state.selected_fys.remove(fy)
                    else:
                        st.session_state.selected_fys.append(fy)
                    st.rerun()

        # Quarter Dropdown
        st.markdown('<div class="rail-section-label">Quarter</div>', unsafe_allow_html=True)
        with st.container(key="quarter_box"):
            q_options = ["All", "Q1", "Q2", "Q3", "Q4"]
            selected_q = st.selectbox(
                "Quarter",
                options=q_options,
                index=q_options.index(st.session_state.selected_quarter),
                label_visibility="collapsed",
                key="quarter_select",
            )
            st.session_state.selected_quarter = selected_q

        # Contract Tier Checkboxes
        st.markdown('<div class="rail-section-label">Contract Tier</div>', unsafe_allow_html=True)
        with st.container(key="tier_panel"):
            for tier in TIER_ORDER:
                short_tier = (
                    tier.replace("Zero / No Award", "Zero Award")
                    .replace("Large (500K-5M)", "Large")
                    .replace("Medium (50K-500K)", "Medium")
                    .replace("Small (<=50K)", "Small")
                    .replace("Mega (>5M)", "Mega (>5M)")
                )
                checked = st.checkbox(
                    short_tier,
                    value=st.session_state.selected_tiers[tier],
                    key=f"chk_tier_{tier}",
                )
                st.session_state.selected_tiers[tier] = checked

        # Clear Filter Pill Button
        with st.container(key="clear_btn"):
            st.button(
                "Clear Filter",
                key="btn_clear_filters",
                on_click=clear_all_filters,
                width="stretch",
            )

        # Footer Badge
        st.markdown(
            '<div class="rail-footer-badge" title="Singapore GeBIZ Procurement FY2021–FY2025">SG</div>',
            unsafe_allow_html=True,
        )

# -----------------------------------------------------------------------------
# Apply Sidebar Filters
# -----------------------------------------------------------------------------
df = df_raw.copy()
if st.session_state.selected_fys:
    df = df[df["financial_year"].isin(st.session_state.selected_fys)]
if st.session_state.selected_quarter != "All":
    df = df[df["award_quarter"] == st.session_state.selected_quarter]
active_tiers = [t for t, v in st.session_state.selected_tiers.items() if v]
if active_tiers:
    df = df[df["contract_tier"].isin(active_tiers)]

# -----------------------------------------------------------------------------
# Main Canvas Rendering
# -----------------------------------------------------------------------------
with col_main:
    st.markdown(
        '<div class="dash-title">SINGAPORE GOVERNMENT PROCUREMENT ANALYSIS</div>',
        unsafe_allow_html=True,
    )

    if df.empty:
        with st.container(border=True, key="card_empty"):
            st.warning(
                "No procurement records match the selected filter combination. Click **Clear Filter** on the left panel to reset."
            )
        st.stop()

    # =========================================================================
    # PAGE 1: OVERVIEW (mirrors Screenshot 1)
    # =========================================================================
    if st.session_state.page == "Overview":
        # 6 KPI Cards Row
        k1, k2, k3, k4, k5, k6 = st.columns(6, gap="small")
        with k1:
            render_kpi_card("tenders", f"{df['tender_no'].nunique():,}", "Total Tenders")
        with k2:
            render_kpi_card("lines", f"{len(df):,}", "Total Award Lines")
        with k3:
            render_kpi_card("spend", fmt_sgd_compact(df["awarded_amt"].sum(), 1), "Total Awarded Spend")
        with k4:
            render_kpi_card("avg", fmt_sgd_compact(df["awarded_amt"].mean(), 2), "Avg Award Value")
        with k5:
            render_kpi_card("med", fmt_sgd_compact(df["awarded_amt"].median(), 1), "Median Award Value")
        with k6:
            render_kpi_card("split", f"{df['is_split_tender'].mean() * 100:.2f}%", "Split Tender Rate")

        st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

        # Row 2: Wide Dual-Donut Card (Left) + Horizontal Bar Card (Right)
        r2_left, r2_right = st.columns([1.85, 1.0], gap="medium")

        with r2_left:
            with st.container(border=True, key="card_p1_donuts"):
                d_col1, d_col2 = st.columns(2, gap="small")

                with d_col1:
                    st.markdown('<div class="card-title">Spend by Procurement Category</div>', unsafe_allow_html=True)
                    cat_df = (
                        df.groupby("procurement_category", as_index=False)["awarded_amt"]
                        .sum()
                        .sort_values("awarded_amt", ascending=False)
                    )
                    total_cat = cat_df["awarded_amt"].sum()
                    cat_df["pct"] = np.where(total_cat > 0, cat_df["awarded_amt"] / total_cat * 100, 0)
                    cat_df["short"] = cat_df["procurement_category"].map(CATEGORY_SHORT)
                    cat_df["lbl"] = cat_df.apply(lambda r: f"{r['short']}<br>{r['pct']:.2f}%", axis=1)

                    fig_d1 = go.Figure(
                        go.Pie(
                            labels=cat_df["procurement_category"],
                            values=cat_df["awarded_amt"],
                            hole=0.58,
                            sort=False,
                            direction="clockwise",
                            marker=dict(
                                colors=[DONUT_CATEGORY_COLORS.get(c, COLORS["sky_blue"]) for c in cat_df["procurement_category"]],
                                line=dict(color="#FFFFFF", width=2),
                            ),
                            text=cat_df["lbl"],
                            textinfo="text",
                            textposition="outside",
                            textfont=dict(size=10, color=COLORS["text_body"]),
                            hovertemplate="<b>%{label}</b><br>Spend: S$%{value:,.0f}<br>Share: %{percent}<extra></extra>",
                            showlegend=False,
                        )
                    )
                    base_plotly_layout(fig_d1, height=250, margin=dict(l=40, r=40, t=18, b=18))
                    st.plotly_chart(fig_d1, width="stretch", config={"displayModeBar": False})

                with d_col2:
                    st.markdown('<div class="card-title">Award Lines by Tender Status</div>', unsafe_allow_html=True)
                    st_df = (
                        df.groupby("tender_detail_status", as_index=False)
                        .size()
                        .rename(columns={"size": "count"})
                        .sort_values("count", ascending=False)
                    )
                    total_st = st_df["count"].sum()
                    st_df["pct"] = np.where(total_st > 0, st_df["count"] / total_st * 100, 0)
                    status_short_map = {
                        "Awarded to Suppliers": "To Suppliers",
                        "Awarded by Items": "By Items",
                        "Award by interface record": "Interface Rec",
                        "Awarded to No Suppliers": "No Suppliers",
                    }
                    st_df["lbl"] = st_df.apply(
                        lambda r: f"{status_short_map.get(r['tender_detail_status'], r['tender_detail_status'])}<br>{r['pct']:.2f}%",
                        axis=1,
                    )
                    status_colors = [
                        COLORS["rose_highlight"],
                        COLORS["sky_blue"],
                        COLORS["pastel_lilac"],
                        COLORS["seafoam_mint"],
                    ]
                    fig_d2 = go.Figure(
                        go.Pie(
                            labels=st_df["tender_detail_status"],
                            values=st_df["count"],
                            hole=0.58,
                            sort=False,
                            direction="clockwise",
                            marker=dict(colors=status_colors[: len(st_df)], line=dict(color="#FFFFFF", width=2)),
                            text=st_df["lbl"],
                            textinfo="text",
                            textposition="outside",
                            textfont=dict(size=10, color=COLORS["text_body"]),
                            hovertemplate="<b>%{label}</b><br>Lines: %{value:,}<br>Share: %{percent}<extra></extra>",
                            showlegend=False,
                        )
                    )
                    base_plotly_layout(fig_d2, height=250, margin=dict(l=40, r=40, t=18, b=18))
                    st.plotly_chart(fig_d2, width="stretch", config={"displayModeBar": False})

        with r2_right:
            with st.container(border=True, key="card_p1_bar1"):
                st.markdown('<div class="card-title">Top Agencies by Total Tenders</div>', unsafe_allow_html=True)
                top_ag_t = (
                    df.groupby("agency", as_index=False)["tender_no"]
                    .nunique()
                    .rename(columns={"tender_no": "tenders"})
                    .sort_values("tenders", ascending=False)
                    .head(5)
                )
                top_ag_t = top_ag_t.iloc[::-1].reset_index(drop=True)
                bar_colors = [
                    COLORS["rose_highlight"] if i == len(top_ag_t) - 1 else COLORS["sakura_pink"]
                    for i in range(len(top_ag_t))
                ]
                fig_b1 = go.Figure(
                    go.Bar(
                        x=top_ag_t["tenders"],
                        y=[shorten_label(a, 24) for a in top_ag_t["agency"]],
                        orientation="h",
                        marker=dict(color=bar_colors),
                        text=[fmt_count_compact(v) for v in top_ag_t["tenders"]],
                        textposition="outside",
                        textfont=dict(size=11, color=COLORS["text_body"]),
                        customdata=top_ag_t["agency"],
                        hovertemplate="<b>%{customdata}</b><br>Unique Tenders: %{x:,}<extra></extra>",
                    )
                )
                fig_b1.update_xaxes(visible=False, range=[0, top_ag_t["tenders"].max() * 1.24])
                fig_b1.update_yaxes(tickfont=dict(size=10.5, color=COLORS["text_secondary"]))
                base_plotly_layout(fig_b1, height=250, margin=dict(l=10, r=28, t=12, b=10))
                st.plotly_chart(fig_b1, width="stretch", config={"displayModeBar": False})

        st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

        # Row 3: Dual Area Chart (Left) + Horizontal Bar Card (Right)
        r3_left, r3_right = st.columns([1.85, 1.0], gap="medium")

        with r3_left:
            with st.container(border=True, key="card_p1_area"):
                st.markdown('<div class="card-title">Avg Award Value & Total Spend by Top 8 Agencies</div>', unsafe_allow_html=True)
                ag8 = (
                    df.groupby("agency", as_index=False)["awarded_amt"]
                    .agg(total_spend="sum", avg_award="mean")
                    .sort_values("total_spend", ascending=False)
                    .head(8)
                    .iloc[::-1]
                    .reset_index(drop=True)
                )
                ag8["total_b"] = ag8["total_spend"] / 1e9
                ag8["avg_m"] = ag8["avg_award"] / 1e6
                ag8["short_ag"] = [shorten_label(a, 14) for a in ag8["agency"]]

                fig_area = go.Figure()
                fig_area.add_trace(
                    go.Scatter(
                        x=ag8["short_ag"],
                        y=ag8["avg_m"],
                        name="Avg Award Value (S$M)",
                        mode="lines+markers",
                        line=dict(color=COLORS["seafoam_mint"], width=2.5),
                        marker=dict(size=6, color=COLORS["seafoam_mint"]),
                        fill="tozeroy",
                        fillcolor="rgba(168, 218, 220, 0.35)",
                        yaxis="y2",
                        customdata=ag8["agency"],
                        hovertemplate="<b>%{customdata}</b><br>Avg Award: S$%{y:.2f}M<extra></extra>",
                    )
                )
                fig_area.add_trace(
                    go.Scatter(
                        x=ag8["short_ag"],
                        y=ag8["total_b"],
                        name="Total Awarded Spend (S$B)",
                        mode="lines+markers+text",
                        line=dict(color=COLORS["pastel_lilac"], width=2.5),
                        marker=dict(size=6, color=COLORS["pastel_lilac"]),
                        fill="tozeroy",
                        fillcolor="rgba(200, 176, 226, 0.38)",
                        text=[f"S${v:.1f}B" for v in ag8["total_b"]],
                        textposition="top center",
                        textfont=dict(size=10, color=COLORS["text_body"]),
                        customdata=ag8["agency"],
                        hovertemplate="<b>%{customdata}</b><br>Total Spend: S$%{y:.2f}B<extra></extra>",
                    )
                )
                fig_area.update_layout(
                    yaxis=dict(
                        showgrid=True,
                        gridcolor=COLORS["grid_line"],
                        griddash="dot",
                        tickprefix="S$",
                        ticksuffix="B",
                        tickfont=dict(size=10, color=COLORS["text_secondary"]),
                        range=[0, ag8["total_b"].max() * 1.25],
                    ),
                    yaxis2=dict(
                        overlaying="y",
                        side="right",
                        showgrid=False,
                        tickprefix="S$",
                        ticksuffix="M",
                        tickfont=dict(size=10, color=COLORS["text_secondary"]),
                        range=[0, ag8["avg_m"].max() * 1.25],
                    ),
                    xaxis=dict(
                        showgrid=False,
                        tickfont=dict(size=10, color=COLORS["text_secondary"]),
                    ),
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.01,
                        xanchor="left",
                        x=0.0,
                        font=dict(size=10.5, color=COLORS["text_secondary"]),
                    ),
                )
                base_plotly_layout(fig_area, height=235, margin=dict(l=16, r=16, t=26, b=16))
                st.plotly_chart(fig_area, width="stretch", config={"displayModeBar": False})

        with r3_right:
            with st.container(border=True, key="card_p1_bar2"):
                st.markdown('<div class="card-title">Top Agencies by Awarded Spend</div>', unsafe_allow_html=True)
                top_ag_s = (
                    df.groupby("agency", as_index=False)["awarded_amt"]
                    .sum()
                    .sort_values("awarded_amt", ascending=False)
                    .head(5)
                )
                top_ag_s = top_ag_s.iloc[::-1].reset_index(drop=True)
                bar_colors2 = [
                    COLORS["rose_highlight"] if i == len(top_ag_s) - 1 else COLORS["sakura_pink"]
                    for i in range(len(top_ag_s))
                ]
                fig_b2 = go.Figure(
                    go.Bar(
                        x=top_ag_s["awarded_amt"],
                        y=[shorten_label(a, 24) for a in top_ag_s["agency"]],
                        orientation="h",
                        marker=dict(color=bar_colors2),
                        text=[fmt_sgd_compact(v, 1) for v in top_ag_s["awarded_amt"]],
                        textposition="outside",
                        textfont=dict(size=11, color=COLORS["text_body"]),
                        customdata=top_ag_s["agency"],
                        hovertemplate="<b>%{customdata}</b><br>Awarded Spend: S$%{x:,.0f}<extra></extra>",
                    )
                )
                fig_b2.update_xaxes(visible=False, range=[0, top_ag_s["awarded_amt"].max() * 1.28])
                fig_b2.update_yaxes(tickfont=dict(size=10.5, color=COLORS["text_secondary"]))
                base_plotly_layout(fig_b2, height=235, margin=dict(l=10, r=32, t=12, b=10))
                st.plotly_chart(fig_b2, width="stretch", config={"displayModeBar": False})

    # =========================================================================
    # PAGE 2: AGENCY & SUPPLIER (mirrors Screenshot 2 — Content Analysis)
    # =========================================================================
    elif st.session_state.page == "Agency & Supplier":
        p2_left, p2_right = st.columns([1.15, 1.85], gap="medium")

        # Apply Page 2 category pill filter for table + page visuals
        cat_choices = [
            "IT & Digital",
            "Works, Infra & Maintenance",
            "General Supplies & Services",
            "Advisory, Audit & Research",
            "Healthcare & Medical",
            "Other / Unclassified",
        ]

        with p2_right:
            # 6 Category Filter Pills across top right (mirrors 6 platform pills)
            pill_cols = st.columns(6, gap="small")
            for idx, cat_name in enumerate(cat_choices):
                is_sel = st.session_state.selected_category_p2 == cat_name
                p_cls = "on" if is_sel else "off"
                with pill_cols[idx]:
                    with st.container(key=f"catpill_{p_cls}_{idx}"):
                        if st.button(
                            CATEGORY_SHORT[cat_name],
                            key=f"btn_catpill_{idx}",
                            width="stretch",
                        ):
                            st.session_state.selected_category_p2 = (
                                "All" if is_sel else cat_name
                            )
                            st.rerun()

        df_p2 = (
            df[df["procurement_category"] == st.session_state.selected_category_p2]
            if st.session_state.selected_category_p2 != "All"
            else df
        )
        if df_p2.empty:
            df_p2 = df

        with p2_left:
            # Top-Left Donut: Award Lines by Tender Structure
            with st.container(border=True, key="card_p2_donut"):
                st.markdown('<div class="card-title">Award Lines by Tender Structure</div>', unsafe_allow_html=True)
                ts_df = (
                    df_p2.groupby("tender_structure", as_index=False)
                    .size()
                    .rename(columns={"size": "count"})
                    .sort_values("count", ascending=False)
                )
                tot_ts = ts_df["count"].sum()
                ts_df["pct"] = np.where(tot_ts > 0, ts_df["count"] / tot_ts * 100, 0)
                ts_df["lbl"] = ts_df.apply(
                    lambda r: f"{r['tender_structure']}<br>{r['pct']:.2f}%", axis=1
                )
                ts_color_map = {
                    "Single-Line Tender": COLORS["seafoam_mint"],
                    "Split Tender": COLORS["rose_highlight"],
                }
                fig_ts = go.Figure(
                    go.Pie(
                        labels=ts_df["tender_structure"],
                        values=ts_df["count"],
                        hole=0.58,
                        sort=False,
                        direction="clockwise",
                        marker=dict(
                            colors=[ts_color_map.get(s, COLORS["sky_blue"]) for s in ts_df["tender_structure"]],
                            line=dict(color="#FFFFFF", width=2),
                        ),
                        text=ts_df["lbl"],
                        textinfo="text",
                        textposition="outside",
                        textfont=dict(size=10.5, color=COLORS["text_body"]),
                        hovertemplate="<b>%{label}</b><br>Lines: %{value:,}<br>Share: %{percent}<extra></extra>",
                        showlegend=False,
                    )
                )
                base_plotly_layout(fig_ts, height=235, margin=dict(l=38, r=38, t=14, b=14))
                st.plotly_chart(fig_ts, width="stretch", config={"displayModeBar": False})

            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

            # Bottom-Left Bubble Visual: Top 12 Suppliers by Awarded Spend
            with st.container(border=True, key="card_p2_bubble"):
                st.markdown('<div class="card-title">Top 12 Suppliers by Awarded Spend</div>', unsafe_allow_html=True)
                sup_df = (
                    df_p2[~df_p2["is_unknown_supplier"]]
                    .groupby("supplier_name_clean", as_index=False)["awarded_amt"]
                    .agg(total_spend="sum", lines="count")
                    .sort_values("total_spend", ascending=False)
                    .head(12)
                    .reset_index(drop=True)
                )
                if not sup_df.empty:
                    sup_df["avg_val_m"] = (sup_df["total_spend"] / sup_df["lines"]) / 1e6
                    sup_df["spend_b"] = sup_df["total_spend"] / 1e9
                    max_s = sup_df["total_spend"].max()
                    sup_df["marker_size"] = 22 + (sup_df["total_spend"] / max_s) * 44
                    sup_df["short_sup"] = [shorten_label(s, 20) for s in sup_df["supplier_name_clean"]]

                    fig_bub = go.Figure(
                        go.Scatter(
                            x=sup_df["lines"],
                            y=sup_df["avg_val_m"],
                            mode="markers+text",
                            marker=dict(
                                size=sup_df["marker_size"],
                                color=COLORS["azure_bubble"],
                                opacity=0.88,
                                line=dict(color="#FFFFFF", width=1.5),
                            ),
                            text=[
                                fmt_sgd_compact(v, 1).replace("S$", "")
                                if idx < 5
                                else ""
                                for idx, v in enumerate(sup_df["total_spend"])
                            ],
                            textposition="middle center",
                            textfont=dict(size=9.5, color="#FFFFFF", family=FONT_FAMILY),
                            customdata=np.stack(
                                [sup_df["supplier_name_clean"], sup_df["spend_b"]], axis=-1
                            ),
                            hovertemplate=(
                                "<b>%{customdata[0]}</b><br>"
                                "Total Spend: S$%{customdata[1]:.2f}B<br>"
                                "Award Lines: %{x:,}<br>"
                                "Avg Contract: S$%{y:.1f}M<extra></extra>"
                            ),
                        )
                    )
                    fig_bub.update_layout(
                        plot_bgcolor=COLORS["map_tint"],
                        xaxis=dict(
                            title="Award Lines",
                            showgrid=True,
                            gridcolor="rgba(255,255,255,0.7)",
                            tickfont=dict(size=9.5, color=COLORS["text_secondary"]),
                            title_font=dict(size=10, color=COLORS["text_secondary"]),
                        ),
                        yaxis=dict(
                            title="Avg Contract (S$M)",
                            showgrid=True,
                            gridcolor="rgba(255,255,255,0.7)",
                            tickfont=dict(size=9.5, color=COLORS["text_secondary"]),
                            title_font=dict(size=10, color=COLORS["text_secondary"]),
                        ),
                    )
                    base_plotly_layout(fig_bub, height=300, margin=dict(l=42, r=14, t=12, b=36))
                    st.plotly_chart(fig_bub, width="stretch", config={"displayModeBar": False})

        with p2_right:
            st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)

            # Data Table Card (mirrors Screenshot 2 table)
            with st.container(border=True, key="card_p2_table"):
                tbl_df = (
                    df_p2.sort_values("awarded_amt", ascending=False)
                    .head(200)[
                        [
                            "tender_no",
                            "agency",
                            "procurement_category",
                            "tender_detail_status",
                            "supplier_name_clean",
                            "awarded_amt",
                            "contract_tier",
                        ]
                    ]
                    .rename(
                        columns={
                            "tender_no": "Tender No",
                            "agency": "Agency",
                            "procurement_category": "Category",
                            "tender_detail_status": "Status",
                            "supplier_name_clean": "Supplier",
                            "awarded_amt": "Awarded Amt (SGD)",
                            "contract_tier": "Contract Tier",
                        }
                    )
                )
                st.dataframe(
                    tbl_df,
                    width="stretch",
                    height=245,
                    hide_index=True,
                    column_config={
                        "Awarded Amt (SGD)": st.column_config.NumberColumn(
                            "Awarded Amt", format="S$%,.0f"
                        ),
                    },
                )

            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

            # Bottom-Right Dual-Line Chart (mirrors Impressions and Views by Region)
            with st.container(border=True, key="card_p2_lines"):
                st.markdown('<div class="card-title">Total Spend vs Mega (>5M) Spend by Top 8 Agencies</div>', unsafe_allow_html=True)
                top8 = (
                    df_p2.groupby("agency", as_index=False)["awarded_amt"]
                    .sum()
                    .rename(columns={"awarded_amt": "total_spend"})
                    .sort_values("total_spend", ascending=False)
                    .head(8)
                    .reset_index(drop=True)
                )
                mega_ag = (
                    df_p2[df_p2["contract_tier"] == "Mega (>5M)"]
                    .groupby("agency", as_index=False)["awarded_amt"]
                    .sum()
                    .rename(columns={"awarded_amt": "mega_spend"})
                )
                top8 = top8.merge(mega_ag, on="agency", how="left").fillna({"mega_spend": 0.0})
                top8["total_b"] = top8["total_spend"] / 1e9
                top8["mega_b"] = top8["mega_spend"] / 1e9
                top8["short_ag"] = [shorten_label(a, 14) for a in top8["agency"]]

                fig_l2 = go.Figure()
                fig_l2.add_trace(
                    go.Scatter(
                        x=top8["short_ag"],
                        y=top8["total_b"],
                        name="Total Awarded Spend",
                        mode="lines+markers+text",
                        line=dict(color=COLORS["sky_blue"], width=2.8),
                        marker=dict(size=6, color=COLORS["sky_blue"]),
                        text=[f"S${v:.2f}B" for v in top8["total_b"]],
                        textposition="top center",
                        textfont=dict(size=9.5, color=COLORS["text_body"]),
                        customdata=top8["agency"],
                        hovertemplate="<b>%{customdata}</b><br>Total Spend: S$%{y:.2f}B<extra></extra>",
                    )
                )
                fig_l2.add_trace(
                    go.Scatter(
                        x=top8["short_ag"],
                        y=top8["mega_b"],
                        name="Mega (>5M) Spend",
                        mode="lines+markers+text",
                        line=dict(color=COLORS["sakura_pink"], width=2.8),
                        marker=dict(size=6, color=COLORS["sakura_pink"]),
                        text=[f"S${v:.2f}B" for v in top8["mega_b"]],
                        textposition="bottom center",
                        textfont=dict(size=9.5, color=COLORS["text_body"]),
                        customdata=top8["agency"],
                        hovertemplate="<b>%{customdata}</b><br>Mega (>5M) Spend: S$%{y:.2f}B<extra></extra>",
                    )
                )
                fig_l2.update_layout(
                    yaxis=dict(
                        visible=False,
                        range=[0, max(top8["total_b"].max(), 0.1) * 1.25],
                    ),
                    xaxis=dict(
                        showgrid=False,
                        tickfont=dict(size=9.5, color=COLORS["text_secondary"]),
                    ),
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.01,
                        xanchor="right",
                        x=1.0,
                        font=dict(size=10.5, color=COLORS["text_secondary"]),
                    ),
                )
                base_plotly_layout(fig_l2, height=235, margin=dict(l=16, r=16, t=28, b=20))
                st.plotly_chart(fig_l2, width="stretch", config={"displayModeBar": False})

    # =========================================================================
    # PAGE 3: PERFORMANCE (mirrors Screenshot 3)
    # =========================================================================
    else:
        p3_left, p3_right = st.columns([1.45, 1.55], gap="medium")

        with p3_left:
            # Top 3 KPI Cards
            pk1, pk2, pk3 = st.columns(3, gap="small")
            unique_sup = df.loc[~df["is_unknown_supplier"], "supplier_name_clean"].nunique()
            with pk1:
                render_kpi_card("uniq_sup", f"{unique_sup:,}", "Unique Suppliers")
            with pk2:
                render_kpi_card("uniq_ag", f"{df['agency'].nunique():,}", "Unique Agencies")
            with pk3:
                render_kpi_card("zero_awd", f"{int(df['is_zero_award'].sum()):,}", "Zero-Award Lines")

            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

            # Middle-Left Stacked Column: Total Award Lines by Year and Month
            with st.container(border=True, key="card_p3_ym"):
                st.markdown('<div class="card-title">Total Award Lines by Year and Month</div>', unsafe_allow_html=True)
                ym_df = (
                    df.groupby(["year_month_sort", "award_year", "award_month_name", "contract_scale_group"], as_index=False)
                    .size()
                    .rename(columns={"size": "lines"})
                    .sort_values("year_month_sort")
                )
                ym_df["ym_label"] = ym_df["award_month_name"] + " " + ym_df["award_year"].astype(str)
                ym_order = (
                    ym_df[["year_month_sort", "ym_label"]]
                    .drop_duplicates()
                    .sort_values("year_month_sort")["ym_label"]
                    .tolist()
                )

                fig_ym = go.Figure()
                for grp in ["Low (<=50K)", "Medium (50K-500K)", "High (>500K)"]:
                    sub = (
                        ym_df[ym_df["contract_scale_group"] == grp]
                        .set_index("ym_label")
                        .reindex(ym_order)
                        .fillna({"lines": 0})
                        .reset_index()
                    )
                    fig_ym.add_trace(
                        go.Bar(
                            x=sub["ym_label"],
                            y=sub["lines"],
                            name=grp,
                            marker=dict(color=SCALE_GROUP_COLORS[grp]),
                            hovertemplate=f"<b>%{{x}}</b><br>{grp}: %{{y:,}} lines<extra></extra>",
                        )
                    )
                fig_ym.update_layout(
                    barmode="stack",
                    xaxis=dict(
                        tickangle=-45,
                        nticks=14,
                        tickfont=dict(size=8.5, color=COLORS["text_secondary"]),
                    ),
                    yaxis=dict(
                        showgrid=True,
                        gridcolor=COLORS["grid_line"],
                        griddash="dot",
                        tickfont=dict(size=9.5, color=COLORS["text_secondary"]),
                    ),
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.01,
                        xanchor="center",
                        x=0.5,
                        font=dict(size=10, color=COLORS["text_secondary"]),
                    ),
                )
                base_plotly_layout(fig_ym, height=225, margin=dict(l=28, r=10, t=28, b=46))
                st.plotly_chart(fig_ym, width="stretch", config={"displayModeBar": False})

            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

            # Bottom-Left Grouped Column: Awarded Spend by Quarter and Category
            with st.container(border=True, key="card_p3_qcat"):
                st.markdown('<div class="card-title">Awarded Spend by Quarter and Category</div>', unsafe_allow_html=True)
                q_cat = (
                    df.groupby(["award_quarter", "procurement_category"], as_index=False)["awarded_amt"]
                    .sum()
                )
                q_cat["spend_b"] = q_cat["awarded_amt"] / 1e9
                top5_cats = (
                    df.groupby("procurement_category")["awarded_amt"]
                    .sum()
                    .sort_values(ascending=False)
                    .head(5)
                    .index.tolist()
                )
                fig_qc = go.Figure()
                for cat in top5_cats:
                    sub = q_cat[q_cat["procurement_category"] == cat].sort_values("award_quarter")
                    fig_qc.add_trace(
                        go.Bar(
                            x=sub["award_quarter"],
                            y=sub["spend_b"],
                            name=CATEGORY_SHORT.get(cat, cat),
                            marker=dict(color=CATEGORY_COLORS.get(cat, COLORS["sky_blue"])),
                            text=[f"{v:.1f}B" for v in sub["spend_b"]],
                            textposition="outside",
                            textfont=dict(size=8.5, color=COLORS["text_secondary"]),
                            hovertemplate=f"<b>{cat}</b><br>%{{x}}: S$%{{y:.2f}}B<extra></extra>",
                        )
                    )
                fig_qc.update_layout(
                    barmode="group",
                    xaxis=dict(tickfont=dict(size=10, color=COLORS["text_secondary"])),
                    yaxis=dict(visible=False, range=[0, max(q_cat["spend_b"].max(), 0.1) * 1.25]),
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.01,
                        xanchor="center",
                        x=0.5,
                        font=dict(size=9.5, color=COLORS["text_secondary"]),
                    ),
                )
                base_plotly_layout(fig_qc, height=230, margin=dict(l=12, r=12, t=30, b=20))
                st.plotly_chart(fig_qc, width="stretch", config={"displayModeBar": False})

        with p3_right:
            # Top-Right Stacked Column: Total Award Lines by Award Day
            with st.container(border=True, key="card_p3_day"):
                st.markdown('<div class="card-title">Total Award Lines by Award Day</div>', unsafe_allow_html=True)
                day_totals = (
                    df.groupby("award_day_name", as_index=False)
                    .size()
                    .rename(columns={"size": "tot"})
                    .sort_values("tot", ascending=False)
                )
                day_order = day_totals["award_day_name"].tolist()
                day_df = (
                    df.groupby(["award_day_name", "contract_scale_group"], as_index=False)
                    .size()
                    .rename(columns={"size": "lines"})
                )
                fig_day = go.Figure()
                for grp in ["Low (<=50K)", "Medium (50K-500K)", "High (>500K)"]:
                    sub = (
                        day_df[day_df["contract_scale_group"] == grp]
                        .set_index("award_day_name")
                        .reindex(day_order)
                        .fillna({"lines": 0})
                        .reset_index()
                    )
                    fig_day.add_trace(
                        go.Bar(
                            x=sub["award_day_name"],
                            y=sub["lines"],
                            name=grp,
                            marker=dict(color=SCALE_GROUP_COLORS[grp]),
                            hovertemplate=f"<b>%{{x}}</b><br>{grp}: %{{y:,}} lines<extra></extra>",
                        )
                    )
                fig_day.update_layout(
                    barmode="stack",
                    xaxis=dict(tickfont=dict(size=9.5, color=COLORS["text_secondary"])),
                    yaxis=dict(
                        showgrid=True,
                        gridcolor=COLORS["grid_line"],
                        griddash="dot",
                        tickfont=dict(size=9.5, color=COLORS["text_secondary"]),
                    ),
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.01,
                        xanchor="center",
                        x=0.5,
                        font=dict(size=10, color=COLORS["text_secondary"]),
                    ),
                )
                base_plotly_layout(fig_day, height=165, margin=dict(l=28, r=10, t=26, b=22))
                st.plotly_chart(fig_day, width="stretch", config={"displayModeBar": False})

            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

            # Middle-Right 100% Horizontal Stacked Bar: Spend Share (%) by Financial Year & Category
            with st.container(border=True, key="card_p3_100bar"):
                st.markdown('<div class="card-title">Spend Share (%) by Financial Year and Category</div>', unsafe_allow_html=True)
                fy_cat = (
                    df.groupby(["financial_year", "procurement_category"], as_index=False)["awarded_amt"]
                    .sum()
                )
                fy_tot = fy_cat.groupby("financial_year")["awarded_amt"].transform("sum")
                fy_cat["pct"] = np.where(fy_tot > 0, fy_cat["awarded_amt"] / fy_tot * 100, 0)
                fy_order = sorted(fy_cat["financial_year"].unique().tolist(), reverse=True)

                fig_100 = go.Figure()
                for cat in [
                    "IT & Digital",
                    "Works, Infra & Maintenance",
                    "Other / Unclassified",
                    "General Supplies & Services",
                    "Advisory, Audit & Research",
                    "Healthcare & Medical",
                ]:
                    sub = (
                        fy_cat[fy_cat["procurement_category"] == cat]
                        .set_index("financial_year")
                        .reindex(fy_order)
                        .fillna({"awarded_amt": 0.0, "pct": 0.0})
                        .reset_index()
                    )
                    fig_100.add_trace(
                        go.Bar(
                            y=sub["financial_year"],
                            x=sub["pct"],
                            name=CATEGORY_SHORT[cat],
                            orientation="h",
                            marker=dict(color=CATEGORY_COLORS[cat], line=dict(color="#FFFFFF", width=0.5)),
                            text=[f"{v:.1f}%" if v >= 7.0 else "" for v in sub["pct"]],
                            textposition="inside",
                            insidetextanchor="middle",
                            textfont=dict(size=9.5, color="#FFFFFF", family=FONT_FAMILY),
                            hovertemplate=f"<b>%{{y}} — {cat}</b><br>Share: %{{x:.2f}}%<extra></extra>",
                        )
                    )
                fig_100.update_layout(
                    barmode="stack",
                    xaxis=dict(visible=False, range=[0, 100]),
                    yaxis=dict(tickfont=dict(size=10, color=COLORS["text_secondary"])),
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.01,
                        xanchor="center",
                        x=0.5,
                        font=dict(size=9.5, color=COLORS["text_secondary"]),
                    ),
                )
                base_plotly_layout(fig_100, height=195, margin=dict(l=46, r=10, t=28, b=10))
                st.plotly_chart(fig_100, width="stretch", config={"displayModeBar": False})

            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

            # Bottom-Right Dual Pies: IT & Digital Spend by FY & Works & Infra Spend by FY
            with st.container(border=True, key="card_p3_pies"):
                pie_c1, pie_c2 = st.columns(2, gap="small")
                pie_colors = [
                    COLORS["teal_frost"],
                    COLORS["sakura_pink"],
                    COLORS["sky_blue"],
                    COLORS["pastel_lilac"],
                    COLORS["sage_mint"],
                ]
                with pie_c1:
                    st.markdown('<div class="card-title">IT & Digital Spend by FY</div>', unsafe_allow_html=True)
                    it_df = (
                        df[df["procurement_category"] == "IT & Digital"]
                        .groupby("financial_year", as_index=False)["awarded_amt"]
                        .sum()
                        .sort_values("awarded_amt", ascending=False)
                    )
                    it_tot = it_df["awarded_amt"].sum()
                    it_df["pct"] = np.where(it_tot > 0, it_df["awarded_amt"] / it_tot * 100, 0)
                    it_df["lbl"] = it_df.apply(lambda r: f"{r['financial_year']}<br>{r['pct']:.2f}%", axis=1)
                    fig_p1 = go.Figure(
                        go.Pie(
                            labels=it_df["financial_year"],
                            values=it_df["awarded_amt"],
                            sort=False,
                            direction="clockwise",
                            marker=dict(colors=pie_colors[: len(it_df)], line=dict(color="#FFFFFF", width=2)),
                            text=it_df["lbl"],
                            textinfo="text",
                            textposition="outside",
                            textfont=dict(size=9.5, color=COLORS["text_body"]),
                            hovertemplate="<b>%{label}</b><br>IT Spend: S$%{value:,.0f}<br>Share: %{percent}<extra></extra>",
                            showlegend=False,
                        )
                    )
                    base_plotly_layout(fig_p1, height=195, margin=dict(l=30, r=30, t=12, b=12))
                    st.plotly_chart(fig_p1, width="stretch", config={"displayModeBar": False})

                with pie_c2:
                    st.markdown('<div class="card-title">Works & Infra Spend by FY</div>', unsafe_allow_html=True)
                    wk_df = (
                        df[df["procurement_category"] == "Works, Infra & Maintenance"]
                        .groupby("financial_year", as_index=False)["awarded_amt"]
                        .sum()
                        .sort_values("awarded_amt", ascending=False)
                    )
                    wk_tot = wk_df["awarded_amt"].sum()
                    wk_df["pct"] = np.where(wk_tot > 0, wk_df["awarded_amt"] / wk_tot * 100, 0)
                    wk_df["lbl"] = wk_df.apply(lambda r: f"{r['financial_year']}<br>{r['pct']:.2f}%", axis=1)
                    fig_p2 = go.Figure(
                        go.Pie(
                            labels=wk_df["financial_year"],
                            values=wk_df["awarded_amt"],
                            sort=False,
                            direction="clockwise",
                            marker=dict(colors=pie_colors[: len(wk_df)], line=dict(color="#FFFFFF", width=2)),
                            text=wk_df["lbl"],
                            textinfo="text",
                            textposition="outside",
                            textfont=dict(size=9.5, color=COLORS["text_body"]),
                            hovertemplate="<b>%{label}</b><br>Works Spend: S$%{value:,.0f}<br>Share: %{percent}<extra></extra>",
                            showlegend=False,
                        )
                    )
                    base_plotly_layout(fig_p2, height=195, margin=dict(l=30, r=30, t=12, b=12))
                    st.plotly_chart(fig_p2, width="stretch", config={"displayModeBar": False})
