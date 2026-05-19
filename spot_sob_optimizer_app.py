import streamlit as st
import pandas as pd
import numpy as np
import io

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="SOB Optimization",
    page_icon="●",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# CUSTOM STYLING — minimal, rounded, soft
# ============================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

    .stApp {
        background: #f7f7f5;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, sans-serif;
        color: #1a1a1a;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}

    .block-container {
        padding-top: 3rem;
        padding-bottom: 4rem;
        max-width: 1100px;
    }

    .hero-eyebrow {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        font-weight: 500;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        color: #9a9a92;
        margin-bottom: 0.9rem;
    }

    .hero-title {
        font-family: 'Inter', sans-serif;
        font-size: 2.6rem;
        font-weight: 600;
        line-height: 1.1;
        letter-spacing: -0.03em;
        color: #0f0f0f;
        margin: 0 0 0.7rem 0;
    }

    .hero-sub {
        font-size: 0.96rem;
        line-height: 1.6;
        color: #6a6a62;
        max-width: 580px;
        margin-bottom: 2.5rem;
        font-weight: 400;
    }

    .section-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        font-weight: 500;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        color: #9a9a92;
        margin: 2.2rem 0 1rem 0;
    }

    .stSelectbox label, .stNumberInput label, .stFileUploader label, .stCheckbox label {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.68rem !important;
        font-weight: 500 !important;
        letter-spacing: 0.14em !important;
        text-transform: uppercase !important;
        color: #7a7a72 !important;
    }

    .stSelectbox > div > div, .stNumberInput > div > div > input {
        background: #ffffff !important;
        border: 1px solid #ebebe5 !important;
        border-radius: 14px !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.98rem !important;
        color: #1a1a1a !important;
        padding: 0.35rem 0.5rem !important;
        transition: all 0.18s ease;
    }

    .stSelectbox > div > div:hover, .stNumberInput > div > div > input:hover {
        border-color: #d4d2c4 !important;
    }

    .stSelectbox > div > div:focus-within, .stNumberInput > div > div > input:focus {
        border-color: #1a1a1a !important;
        box-shadow: 0 0 0 3px rgba(26,26,26,0.05) !important;
    }

    [data-testid="stFileUploader"] {
        background: #ffffff;
        border: 1px dashed #d4d2c4;
        border-radius: 18px;
        padding: 1.2rem;
        transition: all 0.2s ease;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: #1a1a1a;
        background: #fcfcfa;
    }

    [data-testid="stFileUploader"] button {
        background: #1a1a1a !important;
        color: #fafaf7 !important;
        border: none !important;
        border-radius: 999px !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.82rem !important;
        font-weight: 500 !important;
        padding: 0.5rem 1.3rem !important;
    }

    .stDownloadButton button, .stButton button {
        background: #1a1a1a !important;
        color: #fafaf7 !important;
        border: none !important;
        border-radius: 999px !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.92rem !important;
        font-weight: 500 !important;
        padding: 0.85rem 2.2rem !important;
        transition: all 0.2s ease;
    }

    .stDownloadButton button:hover, .stButton button:hover {
        background: #2a2a28 !important;
        transform: translateY(-1px);
        box-shadow: 0 8px 24px rgba(0,0,0,0.12);
    }

    .kpi-grid {
        display: grid;
        grid-template-columns: 2fr 1fr 1fr;
        gap: 14px;
        margin: 0.5rem 0 2rem 0;
    }

    .kpi-card {
        background: #ffffff;
        border: 1px solid #ebebe5;
        border-radius: 22px;
        padding: 1.8rem 1.6rem;
        position: relative;
        transition: all 0.2s ease;
    }

    .kpi-card:hover {
        border-color: #d4d2c4;
        transform: translateY(-1px);
    }

    .kpi-card.primary {
        background: #0f0f0f;
        border-color: #0f0f0f;
        color: #fafaf7;
    }

    .kpi-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.63rem;
        font-weight: 500;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        color: #9a9a92;
        margin-bottom: 1rem;
    }

    .kpi-card.primary .kpi-label {
        color: #8a8a82;
    }

    .kpi-value {
        font-family: 'Inter', sans-serif;
        font-size: 2.2rem;
        font-weight: 600;
        letter-spacing: -0.03em;
        line-height: 1;
        color: #0f0f0f;
    }

    .kpi-card.primary .kpi-value {
        color: #fafaf7;
        font-size: 2.6rem;
    }

    .kpi-sub {
        font-size: 0.82rem;
        color: #7a7a72;
        margin-top: 0.7rem;
        font-weight: 400;
    }

    .kpi-card.primary .kpi-sub {
        color: #a8a89e;
    }

    .kpi-tag {
        position: absolute;
        top: 1.2rem;
        right: 1.3rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.58rem;
        letter-spacing: 0.15em;
        color: #a8a89e;
        background: rgba(255,255,255,0.05);
        padding: 0.3rem 0.7rem;
        border-radius: 999px;
        border: 1px solid rgba(255,255,255,0.08);
    }

    .stAlert {
        border-radius: 14px !important;
        border: 1px solid #ebebe5 !important;
        font-family: 'Inter', sans-serif !important;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #ebebe5;
        border-radius: 16px;
        overflow: hidden;
    }

    .stSpinner > div {
        border-top-color: #1a1a1a !important;
    }

    .period-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.7rem;
        background: #ffffff;
        border: 1px solid #ebebe5;
        border-radius: 999px;
        padding: 0.55rem 1.1rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        color: #5a5a52;
        margin: 0.5rem 0 0 0;
    }

    .period-badge .arrow {
        color: #c0bdb0;
    }

    .period-badge .now {
        color: #0f0f0f;
        font-weight: 500;
    }

    /* Info pill — small inline note */
    .info-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: #fffaee;
        border: 1px solid #f0e4c2;
        border-radius: 999px;
        padding: 0.5rem 1rem;
        font-family: 'Inter', sans-serif;
        font-size: 0.82rem;
        color: #6b5a2a;
        margin: 0.8rem 0;
    }

    .info-pill.ok {
        background: #f0f7f0;
        border-color: #d4e6d4;
        color: #3a5a3a;
    }

    .info-pill .dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: currentColor;
    }

    /* Expander — rounded */
    .streamlit-expanderHeader, [data-testid="stExpander"] {
        border-radius: 14px !important;
        border: 1px solid #ebebe5 !important;
        background: #ffffff !important;
    }

    .foot-note {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.65rem;
        color: #b0b0a8;
        letter-spacing: 0.15em;
        margin-top: 3.5rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# HELPER FUNCTIONS — UNCHANGED FROM ORIGINAL
# ============================================================
def compute_savings(df1, df2, y1, y2, plant_col='Plant', mat_col='Material', vendor_col='Supplier', qty_col='Quantity', price_col='Price'):
    df1 = df1.copy(); df1['Year'] = y1
    df2 = df2.copy(); df2['Year'] = y2
    allrows = pd.concat([df1, df2], ignore_index=True)

    allrows['_PxQ'] = allrows[price_col] * allrows[qty_col]
    g = (allrows.groupby([plant_col, mat_col, vendor_col, 'Year'])
                .agg(Qty=(qty_col,'sum'), PxQ=('_PxQ','sum')).reset_index())

    g['Price'] = np.where(g['Qty'] != 0, g['PxQ'] / g['Qty'], np.nan)
    g = g[g['Qty'].notna()]

    wide = g.pivot_table(index=[plant_col, mat_col, vendor_col], columns='Year',
                         values=['Price','Qty'], aggfunc='first').reset_index()

    new_cols = []
    for col in wide.columns:
        if isinstance(col, tuple):
            parts = [str(c) for c in col if pd.notna(c) and str(c).strip() != '']
            new_cols.append('_'.join(parts))
        else:
            new_cols.append(str(col))
    wide.columns = new_cols

    for c in [f'Price_{y1}', f'Price_{y2}', f'Qty_{y1}', f'Qty_{y2}']:
        if c not in wide.columns: wide[c] = np.nan

    out = []

    for (plant, material), grp in wide.groupby([plant_col, mat_col]):
        grp = grp.copy()

        actual_1 = grp.loc[grp[f'Price_{y1}'].notna(), f'Price_{y1}']
        actual_2 = grp.loc[grp[f'Price_{y2}'].notna(), f'Price_{y2}']

        if actual_1.empty or actual_2.empty:
            continue

        market_delta = actual_2.mean() - actual_1.mean()

        grp[f'Filled_{y1}'] = grp[f'Price_{y1}'].isna()
        grp[f'Filled_{y2}'] = grp[f'Price_{y2}'].isna()

        grp.loc[grp[f'Filled_{y2}'] & grp[f'Price_{y1}'].notna(), f'Price_{y2}'] = grp[f'Price_{y1}'] + market_delta
        grp.loc[grp[f'Filled_{y1}'] & grp[f'Price_{y2}'].notna(), f'Price_{y1}'] = grp[f'Price_{y2}'] - market_delta

        grp[f'Qty_{y1}'] = grp[f'Qty_{y1}'].fillna(0)
        grp[f'Qty_{y2}'] = grp[f'Qty_{y2}'].fillna(0)
        tq1, tq2 = grp[f'Qty_{y1}'].sum(), grp[f'Qty_{y2}'].sum()

        grp[f'SOB_{y1}'] = grp[f'Qty_{y1}'] / tq1 if tq1 else 0.0
        grp[f'SOB_{y2}'] = grp[f'Qty_{y2}'] / tq2 if tq2 else 0.0

        grp[f'Rank_{y1}'] = grp[f'Price_{y1}'].rank(method='first').astype(int)
        grp[f'Rank_{y2}'] = grp[f'Price_{y2}'].rank(method='first').astype(int)

        grp[f'Total_Qty_{y2}'] = tq2
        grp['Actual Delta SOB'] = grp[f'SOB_{y2}'] - grp[f'SOB_{y1}']
        grp['Actual_Savings'] = grp['Actual Delta SOB'] * tq2 * grp[f'Price_{y2}']

        out.append(grp)

    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def fmt_money(val):
    if pd.isna(val) or val is None:
        return "—"
    abs_v = abs(val)
    sign = "−" if val < 0 else ""
    if abs_v >= 1_000_000_000:
        return f"{sign}{abs_v/1_000_000_000:.2f}B"
    if abs_v >= 1_000_000:
        return f"{sign}{abs_v/1_000_000:.2f}M"
    if abs_v >= 1_000:
        return f"{sign}{abs_v/1_000:.1f}K"
    return f"{sign}{abs_v:,.0f}"


REQUIRED_COLUMNS = ['Supplier', 'Plant', 'Material', 'Material Description',
                    'Item', 'Purchase order', 'Posting Date',
                    'Qty in order unit', 'PO type', 'Quantity', 'Price']


def validate_sheet(df):
    """Check whether the loaded sheet has the required columns."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    return len(missing) == 0, missing


# ============================================================
# HERO
# ============================================================
st.markdown('<div class="hero-eyebrow">● &nbsp; Procurement Intelligence</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Share of Business Optimization</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="hero-sub">Upload your spot-purchase ledger, choose a target month, '
    'and surface vendor-level savings benchmarked against the same window a year prior.</p>',
    unsafe_allow_html=True
)

# ============================================================
# INPUTS
# ============================================================
st.markdown('<div class="section-label">01 — Configure period</div>', unsafe_allow_html=True)

months = {
    'January': 1, 'February': 2, 'March': 3, 'April': 4,
    'May': 5, 'June': 6, 'July': 7, 'August': 8,
    'September': 9, 'October': 10, 'November': 11, 'December': 12
}

col1, col2 = st.columns(2)
with col1:
    selected_month_name = st.selectbox("Target month", options=list(months.keys()), index=3)
with col2:
    selected_year = st.number_input("Target year", min_value=2000, max_value=2100, value=2026, step=1)

target_month = months[selected_month_name]
previous_year = selected_year - 1

st.markdown(
    f'<div class="period-badge">'
    f'<span>{selected_month_name} {previous_year}</span>'
    f'<span class="arrow">→</span>'
    f'<span class="now">{selected_month_name} {selected_year}</span>'
    f'</div>',
    unsafe_allow_html=True
)

st.markdown('<div class="section-label">02 — Upload ledger</div>', unsafe_allow_html=True)
uploaded_file = st.file_uploader("Excel workbook (.xlsx)", type=['xlsx'], label_visibility="collapsed")

# ============================================================
# SHEET SELECTION (Safety Feature)
# ============================================================
df = None
selected_sheet = None

if uploaded_file is not None:
    try:
        # Read the workbook structure once to discover sheet names
        xls = pd.ExcelFile(uploaded_file)
        available_sheets = xls.sheet_names

        # Determine default sheet: 'GRN data' if present, else first sheet
        if 'GRN data' in available_sheets:
            default_idx = available_sheets.index('GRN data')
            auto_found = True
        else:
            default_idx = 0
            auto_found = False

        st.markdown('<div class="section-label">03 — Sheet selection</div>', unsafe_allow_html=True)

        # Status pill
        if auto_found:
            st.markdown(
                '<div class="info-pill ok"><span class="dot"></span>'
                "<span><b>'GRN data'</b> sheet detected automatically. You can override below if needed.</span>"
                '</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                '<div class="info-pill"><span class="dot"></span>'
                "<span><b>'GRN data'</b> sheet not found. Please pick the correct sheet from your workbook.</span>"
                '</div>',
                unsafe_allow_html=True
            )

        # Manual override toggle (always available)
        override = st.checkbox(
            "Manually choose sheet",
            value=not auto_found,
            help="Enable this if the wrong sheet is being read or your data is stored under a different sheet name."
        )

        if override:
            selected_sheet = st.selectbox(
                "Available sheets",
                options=available_sheets,
                index=default_idx
            )
        else:
            selected_sheet = available_sheets[default_idx]

        # Load the chosen sheet
        df = pd.read_excel(uploaded_file, sheet_name=selected_sheet)

        # Validate required columns
        is_valid, missing = validate_sheet(df)

        if not is_valid:
            st.error(
                f"Sheet **'{selected_sheet}'** is missing required columns: "
                f"`{', '.join(missing)}`. "
                f"Please enable **'Manually choose sheet'** above and pick a different sheet, "
                f"or re-upload a workbook that contains these columns."
            )
            # Show a quick column preview to help the user diagnose
            with st.expander("View columns present in this sheet"):
                st.write(list(df.columns))
            df = None  # block downstream processing
        else:
            st.markdown(
                f'<div class="info-pill ok"><span class="dot"></span>'
                f"<span>Reading <b>{len(df):,}</b> rows from <b>'{selected_sheet}'</b>. "
                f"All required columns present.</span>"
                f'</div>',
                unsafe_allow_html=True
            )

    except Exception as e:
        st.error(f"Could not open the workbook: {e}")
        df = None

# ============================================================
# PROCESS
# ============================================================
if df is not None:
    try:
        with st.spinner('Filtering spot purchases & removing reversals…'):
            cols_to_match = ['Supplier', 'Plant', 'Material', 'Material Description', 'Item', 'Purchase order', 'Posting Date']
            mask_negative = df['Qty in order unit'] < 0

            df = df.groupby(cols_to_match).filter(lambda x: not (x['Qty in order unit'] < 0).any())

            df['Plant'] = df['Plant'].replace('PFO7', 'CPO7')
            df = df[df['PO type'] == 'Spot'].copy()

            df1 = df[(df['Posting Date'].dt.month == target_month) & (df['Posting Date'].dt.year == previous_year)].copy()
            df2 = df[(df['Posting Date'].dt.month == target_month) & (df['Posting Date'].dt.year == selected_year)].copy()

        if df1.empty or df2.empty:
            st.error(f"Insufficient data for {selected_month_name} {previous_year} vs {selected_year}. Try a different period or sheet.")
        else:
            with st.spinner('Benchmarking prices & computing SOB shifts…'):
                result = compute_savings(df1, df2, y1=previous_year, y2=selected_year)

                if not result.empty:
                    st.markdown('<div class="section-label">04 — Results</div>', unsafe_allow_html=True)

                    # ----- Totals -----
                    raw_total = result['Actual_Savings'].sum()
                    total_display = -raw_total

                    plant_savings = result.groupby('Plant')['Actual_Savings'].sum()
                    plants_in_savings = (plant_savings < 0).sum()
                    plants_in_loss = (plant_savings > 0).sum()
                    vendor_count = result['Supplier'].nunique()
                    material_count = result['Material'].nunique()

                    badge_text = "NET SAVINGS" if total_display >= 0 else "EXCESS SPEND"
                    display_value = fmt_money(total_display)
                    sub_text = (
                        f"{plants_in_savings} plant{'s' if plants_in_savings != 1 else ''} "
                        f"contributing savings · {plants_in_loss} above baseline"
                    )

                    st.markdown(
                        f'''
                        <div class="kpi-grid">
                            <div class="kpi-card primary">
                                <div class="kpi-tag">{badge_text}</div>
                                <div class="kpi-label">Total savings</div>
                                <div class="kpi-value">{display_value}</div>
                                <div class="kpi-sub">{sub_text}</div>
                            </div>
                            <div class="kpi-card">
                                <div class="kpi-label">Vendors</div>
                                <div class="kpi-value">{vendor_count}</div>
                                <div class="kpi-sub">across the analyzed window</div>
                            </div>
                            <div class="kpi-card">
                                <div class="kpi-label">Materials</div>
                                <div class="kpi-value">{material_count}</div>
                                <div class="kpi-sub">tracked plant-material pairs</div>
                            </div>
                        </div>
                        ''',
                        unsafe_allow_html=True
                    )

                    # ----- Plant breakdown -----
                    st.markdown('<div class="section-label">Plant-level breakdown</div>', unsafe_allow_html=True)
                    plant_summary = (
                        result.groupby('Plant')['Actual_Savings']
                              .sum()
                              .reset_index()
                              .sort_values('Actual_Savings')
                    )
                    plant_summary['Savings'] = (-plant_summary['Actual_Savings']).apply(fmt_money)
                    plant_summary['Status'] = plant_summary['Actual_Savings'].apply(
                        lambda v: '↓ Savings' if v < 0 else ('↑ Excess' if v > 0 else '— Flat')
                    )
                    plant_summary = plant_summary[['Plant', 'Savings', 'Status']]
                    st.dataframe(plant_summary, use_container_width=True, hide_index=True)

                    # ----- Detail preview -----
                    st.markdown('<div class="section-label">Detail preview</div>', unsafe_allow_html=True)
                    preview_cols = ['Plant', 'Material', 'Supplier',
                                    f'Rank_{selected_year}', f'SOB_{selected_year}',
                                    f'Rank_{previous_year}', f'SOB_{previous_year}',
                                    'Actual Delta SOB', 'Actual_Savings']
                    preview_cols = [c for c in preview_cols if c in result.columns]
                    st.dataframe(result[preview_cols].head(10), use_container_width=True, hide_index=True)

                    # ----- Download (UNCHANGED OUTPUT) -----
                    st.markdown('<div class="section-label">05 — Export</div>', unsafe_allow_html=True)
                    csv_buffer = io.StringIO()
                    result.to_csv(csv_buffer, index=False)
                    csv_data = csv_buffer.getvalue()

                    st.download_button(
                        label="Download processed CSV",
                        data=csv_data,
                        file_name=f"Savings_Benchmarked_{selected_month_name}_{selected_year}.csv",
                        mime="text/csv",
                        type="primary"
                    )
                else:
                    st.warning("Processed successfully, but no matching cross-year data groups were found.")

    except Exception as e:
        st.error(f"Something went wrong while processing: {e}")

st.markdown(
    '<div class="foot-note">SOB OPTIMIZATION · BUILT FOR PROCUREMENT TEAMS</div>',
    unsafe_allow_html=True
)
