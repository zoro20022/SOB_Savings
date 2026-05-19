import streamlit as st
import pandas as pd
import numpy as np
import io

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="SOB Optimization",
    page_icon="◐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# CUSTOM STYLING — refined minimal aesthetic
# ============================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Inter+Tight:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

    /* Reset & base */
    .stApp {
        background: #fafaf7;
        background-image:
            radial-gradient(at 0% 0%, rgba(20, 30, 50, 0.03) 0px, transparent 50%),
            radial-gradient(at 100% 100%, rgba(80, 60, 30, 0.025) 0px, transparent 50%);
    }

    html, body, [class*="css"] {
        font-family: 'Inter Tight', -apple-system, sans-serif;
        color: #1a1a1a;
    }

    /* Hide Streamlit chrome */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}

    /* Block container */
    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 4rem;
        max-width: 1200px;
    }

    /* Headline / hero */
    .hero-eyebrow {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        font-weight: 500;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        color: #8a8a82;
        margin-bottom: 0.75rem;
    }

    .hero-title {
        font-family: 'Instrument Serif', serif;
        font-size: 3.4rem;
        font-weight: 400;
        line-height: 1.05;
        letter-spacing: -0.02em;
        color: #0f0f0f;
        margin: 0 0 0.6rem 0;
    }

    .hero-title em {
        font-style: italic;
        color: #4a5c3a;
    }

    .hero-sub {
        font-size: 0.98rem;
        line-height: 1.6;
        color: #5a5a52;
        max-width: 600px;
        margin-bottom: 2.5rem;
        font-weight: 400;
    }

    /* Divider line */
    .thin-rule {
        border: none;
        border-top: 1px solid #e6e4dc;
        margin: 2rem 0 1.5rem 0;
    }

    /* Section labels */
    .section-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        font-weight: 500;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        color: #8a8a82;
        margin: 1.5rem 0 0.8rem 0;
    }

    /* Streamlit widget overrides */
    .stSelectbox label, .stNumberInput label, .stFileUploader label {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.7rem !important;
        font-weight: 500 !important;
        letter-spacing: 0.15em !important;
        text-transform: uppercase !important;
        color: #6a6a62 !important;
    }

    .stSelectbox > div > div, .stNumberInput > div > div > input {
        background: #ffffff !important;
        border: 1px solid #e6e4dc !important;
        border-radius: 2px !important;
        font-family: 'Inter Tight', sans-serif !important;
        font-size: 1rem !important;
        color: #1a1a1a !important;
        transition: border-color 0.2s ease;
    }

    .stSelectbox > div > div:hover, .stNumberInput > div > div > input:hover {
        border-color: #c0bdb0 !important;
    }

    .stSelectbox > div > div:focus-within, .stNumberInput > div > div > input:focus {
        border-color: #4a5c3a !important;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        background: #ffffff;
        border: 1px dashed #c0bdb0;
        border-radius: 4px;
        padding: 1rem;
        transition: all 0.2s ease;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: #4a5c3a;
        background: #fcfcf8;
    }

    [data-testid="stFileUploader"] button {
        background: #1a1a1a !important;
        color: #fafaf7 !important;
        border: none !important;
        border-radius: 2px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.75rem !important;
        font-weight: 500 !important;
        letter-spacing: 0.1em !important;
        text-transform: uppercase !important;
        padding: 0.5rem 1.2rem !important;
    }

    /* Download button */
    .stDownloadButton button, .stButton button {
        background: #1a1a1a !important;
        color: #fafaf7 !important;
        border: none !important;
        border-radius: 2px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.78rem !important;
        font-weight: 500 !important;
        letter-spacing: 0.15em !important;
        text-transform: uppercase !important;
        padding: 0.85rem 2rem !important;
        transition: all 0.2s ease;
    }

    .stDownloadButton button:hover, .stButton button:hover {
        background: #4a5c3a !important;
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(74, 92, 58, 0.18);
    }

    /* KPI Cards */
    .kpi-grid {
        display: grid;
        grid-template-columns: 2fr 1fr 1fr;
        gap: 1px;
        background: #e6e4dc;
        border: 1px solid #e6e4dc;
        margin: 1rem 0 2rem 0;
    }

    .kpi-card {
        background: #ffffff;
        padding: 1.75rem 1.5rem;
        position: relative;
    }

    .kpi-card.primary {
        background: linear-gradient(135deg, #0f0f0f 0%, #2a2a28 100%);
        color: #fafaf7;
    }

    .kpi-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.65rem;
        font-weight: 500;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        color: #8a8a82;
        margin-bottom: 0.8rem;
    }

    .kpi-card.primary .kpi-label {
        color: #a8a89e;
    }

    .kpi-value {
        font-family: 'Instrument Serif', serif;
        font-size: 2.4rem;
        font-weight: 400;
        letter-spacing: -0.02em;
        line-height: 1;
        color: #0f0f0f;
    }

    .kpi-card.primary .kpi-value {
        color: #fafaf7;
        font-size: 2.8rem;
    }

    .kpi-value.positive { color: #b8503a; }
    .kpi-value.negative { color: #4a7c4a; }

    .kpi-card.primary .kpi-value.positive { color: #ff9270; }
    .kpi-card.primary .kpi-value.negative { color: #9fd49f; }

    .kpi-sub {
        font-size: 0.8rem;
        color: #6a6a62;
        margin-top: 0.5rem;
        font-weight: 400;
    }

    .kpi-card.primary .kpi-sub {
        color: #a8a89e;
    }

    .kpi-tag {
        position: absolute;
        top: 1rem;
        right: 1rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.6rem;
        letter-spacing: 0.1em;
        color: #8a8a82;
    }

    /* Alerts override */
    .stAlert {
        border-radius: 2px !important;
        border-left-width: 3px !important;
        font-family: 'Inter Tight', sans-serif !important;
    }

    /* Dataframe */
    [data-testid="stDataFrame"] {
        border: 1px solid #e6e4dc;
        border-radius: 2px;
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: #4a5c3a !important;
    }

    /* Period badge */
    .period-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.6rem;
        background: #ffffff;
        border: 1px solid #e6e4dc;
        border-radius: 2px;
        padding: 0.5rem 0.9rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        color: #4a4a42;
        margin-bottom: 1.5rem;
    }

    .period-badge .arrow {
        color: #b0ad9d;
    }

    .period-badge .now {
        color: #4a5c3a;
        font-weight: 500;
    }

    /* Footer note */
    .foot-note {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        color: #a0a098;
        letter-spacing: 0.08em;
        margin-top: 3rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# HELPER FUNCTIONS — UNCHANGED FROM ORIGINAL
# ============================================================
def compute_savings(df1, df2, y1, y2, plant_col='Plant', mat_col='Material', vendor_col='Supplier', qty_col='Quantity', price_col='Price'):
    # 1. Prepare and Combine Data
    df1 = df1.copy(); df1['Year'] = y1
    df2 = df2.copy(); df2['Year'] = y2
    allrows = pd.concat([df1, df2], ignore_index=True)

    # 2. Vendor-level weighted price calculation
    allrows['_PxQ'] = allrows[price_col] * allrows[qty_col]
    g = (allrows.groupby([plant_col, mat_col, vendor_col, 'Year'])
                .agg(Qty=(qty_col,'sum'), PxQ=('_PxQ','sum')).reset_index())

    g['Price'] = np.where(g['Qty'] != 0, g['PxQ'] / g['Qty'], np.nan)
    g = g[g['Qty'].notna()]

    # 3. Pivot to wide format (Groups by Plant, Material, and Vendor)
    wide = g.pivot_table(index=[plant_col, mat_col, vendor_col], columns='Year',
                         values=['Price','Qty'], aggfunc='first').reset_index()

    # Robust MultiIndex flattening to prevent 'Plant_None' bugs across Pandas versions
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

    # 4. Process each Plant-Material group
    for (plant, material), grp in wide.groupby([plant_col, mat_col]):
        grp = grp.copy()

        # Market Benchmark using Actual (non-filled) prices
        actual_1 = grp.loc[grp[f'Price_{y1}'].notna(), f'Price_{y1}']
        actual_2 = grp.loc[grp[f'Price_{y2}'].notna(), f'Price_{y2}']

        if actual_1.empty or actual_2.empty:
            continue

        market_delta = actual_2.mean() - actual_1.mean()

        # Bidirectional Backfill
        grp[f'Filled_{y1}'] = grp[f'Price_{y1}'].isna()
        grp[f'Filled_{y2}'] = grp[f'Price_{y2}'].isna()

        grp.loc[grp[f'Filled_{y2}'] & grp[f'Price_{y1}'].notna(), f'Price_{y2}'] = grp[f'Price_{y1}'] + market_delta
        grp.loc[grp[f'Filled_{y1}'] & grp[f'Price_{y2}'].notna(), f'Price_{y1}'] = grp[f'Price_{y2}'] - market_delta

        # 5. Share of Business (SOB)
        grp[f'Qty_{y1}'] = grp[f'Qty_{y1}'].fillna(0)
        grp[f'Qty_{y2}'] = grp[f'Qty_{y2}'].fillna(0)
        tq1, tq2 = grp[f'Qty_{y1}'].sum(), grp[f'Qty_{y2}'].sum()

        grp[f'SOB_{y1}'] = grp[f'Qty_{y1}'] / tq1 if tq1 else 0.0
        grp[f'SOB_{y2}'] = grp[f'Qty_{y2}'] / tq2 if tq2 else 0.0

        # 6. Rank Calculation (Optional for reporting, no longer used for mapping)
        grp[f'Rank_{y1}'] = grp[f'Price_{y1}'].rank(method='first').astype(int)
        grp[f'Rank_{y2}'] = grp[f'Price_{y2}'].rank(method='first').astype(int)

        # 7. Savings Calculation (Direct Same-Vendor Comparison)
        grp[f'Total_Qty_{y2}'] = tq2

        # Calculate Delta SOB directly comparing the same vendor's SOB in Y2 vs Y1
        grp['Actual Delta SOB'] = grp[f'SOB_{y2}'] - grp[f'SOB_{y1}']

        # Calculate Final Actual Savings
        grp['Actual_Savings'] = grp['Actual Delta SOB'] * tq2 * grp[f'Price_{y2}']

        out.append(grp)

    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def fmt_money(val):
    """Format a number as currency-like string with K/M/B suffix."""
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


# ============================================================
# HERO
# ============================================================
st.markdown('<div class="hero-eyebrow">◐ &nbsp; Procurement Intelligence</div>', unsafe_allow_html=True)
st.markdown(
    '<h1 class="hero-title">Share of Business <em>Optimization.</em></h1>',
    unsafe_allow_html=True
)
st.markdown(
    '<p class="hero-sub">Upload your spot-purchase ledger, choose a target month, '
    'and surface vendor-level savings benchmarked against the same window a year prior.</p>',
    unsafe_allow_html=True
)

st.markdown('<hr class="thin-rule">', unsafe_allow_html=True)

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
# PROCESS
# ============================================================
if uploaded_file is not None:
    try:
        with st.spinner('Reading workbook & filtering spot purchases…'):
            df = pd.read_excel(uploaded_file, sheet_name='GRN data')

            cols_to_match = ['Supplier', 'Plant', 'Material', 'Material Description', 'Item', 'Purchase order', 'Posting Date']
            mask_negative = df['Qty in order unit'] < 0

            df = df.groupby(cols_to_match).filter(lambda x: not (x['Qty in order unit'] < 0).any())

            df['Plant'] = df['Plant'].replace('PFO7', 'CPO7')
            df = df[df['PO type'] == 'Spot'].copy()

            df1 = df[(df['Posting Date'].dt.month == target_month) & (df['Posting Date'].dt.year == previous_year)].copy()
            df2 = df[(df['Posting Date'].dt.month == target_month) & (df['Posting Date'].dt.year == selected_year)].copy()

        if df1.empty or df2.empty:
            st.error(f"Insufficient data for {selected_month_name} {previous_year} vs {selected_year}. Try a different period.")
        else:
            with st.spinner('Benchmarking prices & computing SOB shifts…'):
                result = compute_savings(df1, df2, y1=previous_year, y2=selected_year)

                if not result.empty:
                    st.markdown('<hr class="thin-rule">', unsafe_allow_html=True)
                    st.markdown('<div class="section-label">03 — Results</div>', unsafe_allow_html=True)

                    # ----- Totals -----
                    total_savings = result['Actual_Savings'].sum()
                    plant_savings = result.groupby('Plant')['Actual_Savings'].sum()
                    plants_in_savings = (plant_savings < 0).sum()
                    plants_in_loss = (plant_savings > 0).sum()
                    vendor_count = result['Supplier'].nunique()
                    material_count = result['Material'].nunique()

                    # Savings convention: negative = savings (good), positive = excess spend (bad)
                    is_savings = total_savings < 0
                    badge_text = "NET SAVINGS" if is_savings else "EXCESS SPEND"
                    value_class = "negative" if is_savings else "positive"
                    display_value = fmt_money(total_savings)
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
                                <div class="kpi-value {value_class}">{display_value}</div>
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
                    plant_summary.columns = ['Plant', 'Net Savings']
                    plant_summary['Status'] = plant_summary['Net Savings'].apply(
                        lambda v: '↓ Savings' if v < 0 else ('↑ Excess' if v > 0 else '— Flat')
                    )
                    plant_summary['Net Savings'] = plant_summary['Net Savings'].apply(fmt_money)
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
                    st.markdown('<div class="section-label">04 — Export</div>', unsafe_allow_html=True)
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
