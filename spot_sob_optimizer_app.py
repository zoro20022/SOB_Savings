import streamlit as st
import pandas as pd
import numpy as np
import io

# Set page configuration
st.set_page_config(page_title="SOB Optimization App", layout="wide")
st.title("📊 Share of Business (SOB) Optimization")

st.markdown("""
Upload your `SOB optimzation in spot.xlsx` file. Select the target month and year you wish to analyze. 
The app will automatically compare it against the exact same month in the previous year.
""")

# --- Helper Functions (Adapted for dynamic years) ---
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

    # 3. Pivot to wide format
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

        # 6. Rank-Based Delta Logic
        grp[f'Rank_{y1}'] = grp[f'Price_{y1}'].rank(method='first').astype(int)
        grp[f'Rank_{y2}'] = grp[f'Price_{y2}'].rank(method='first').astype(int)

        rank_1_sob_map = grp.set_index(f'Rank_{y1}')[f'SOB_{y1}'].to_dict()
        grp[f'SOB_{y1}_at_Rank'] = grp[f'Rank_{y2}'].map(rank_1_sob_map).fillna(0)

        # 7. Savings Calculation
        grp[f'Total_Qty_{y2}'] = tq2
        
        # Calculate Actual Delta SOB directly here to avoid secondary groupby issues
        grp['Actual Delta SOB'] = grp[f'SOB_{y2}'] - grp[f'SOB_{y1}_at_Rank']
        
        # Calculate Final Actual Savings
        grp['Actual_Savings'] = grp['Actual Delta SOB'] * tq2 * grp[f'Price_{y2}']

        out.append(grp)

    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


# --- UI and Data Processing Pipeline ---
# 1. User Inputs
col1, col2 = st.columns(2)
months = {
    'January': 1, 'February': 2, 'March': 3, 'April': 4,
    'May': 5, 'June': 6, 'July': 7, 'August': 8,
    'September': 9, 'October': 10, 'November': 11, 'December': 12
}

with col1:
    selected_month_name = st.selectbox("Select Target Month", options=list(months.keys()), index=3) # Default April
with col2:
    selected_year = st.number_input("Select Target Year (e.g. 2026)", min_value=2000, max_value=2100, value=2026, step=1)

target_month = months[selected_month_name]
previous_year = selected_year - 1

uploaded_file = st.file_uploader("Upload Excel File", type=['xlsx'])

if uploaded_file is not None:
    try:
        with st.spinner('Loading and cleaning data...'):
            # Load Data
            df = pd.read_excel(uploaded_file, sheet_name='GRN data')
            
            # Remove Reversals
            cols_to_match = ['Supplier', 'Plant', 'Material', 'Material Description', 'Item', 'Purchase order', 'Posting Date']
            mask_negative = df['Qty in order unit'] < 0
            
            df = df.groupby(cols_to_match).filter(lambda x: not (x['Qty in order unit'] < 0).any())
            
            # Standardize and Filter 'Spot'
            df['Plant'] = df['Plant'].replace('PFO7', 'CPO7')
            df = df[df['PO type'] == 'Spot'].copy()
            
            # Split by Dates
            df1 = df[(df['Posting Date'].dt.month == target_month) & (df['Posting Date'].dt.year == previous_year)].copy()
            df2 = df[(df['Posting Date'].dt.month == target_month) & (df['Posting Date'].dt.year == selected_year)].copy()

        if df1.empty or df2.empty:
            st.error(f"Not enough data found for {selected_month_name} {previous_year} vs {selected_year}. Please check your dates.")
        else:
            with st.spinner('Calculating Benchmarks and Savings...'):
                # Process Data
                result = compute_savings(df1, df2, y1=previous_year, y2=selected_year)
                
                if not result.empty:
                    st.success("✅ Data processed successfully!")
                    
                    # Display preview
                    st.subheader("Data Preview")
                    
                    # Safely select columns for preview
                    preview_cols = ['Plant', 'Material', 'Supplier', f'Rank_{selected_year}', f'SOB_{selected_year}', f'Rank_{previous_year}', f'SOB_{previous_year}', 'Actual Delta SOB', 'Actual_Savings']
                    preview_cols = [c for c in preview_cols if c in result.columns]
                    st.dataframe(result[preview_cols].head(10))
                    
                    # Conversion for Download
                    csv_buffer = io.StringIO()
                    result.to_csv(csv_buffer, index=False)
                    csv_data = csv_buffer.getvalue()

                    # Download Button
                    st.download_button(
                        label="⬇️ Download Processed CSV",
                        data=csv_data,
                        file_name=f"Savings_Benchmarked_{selected_month_name}_{selected_year}.csv",
                        mime="text/csv",
                        type="primary"
                    )
                else:
                    st.warning("Processed successfully, but no matching cross-year data groups were found.")

    except Exception as e:
        st.error(f"An error occurred: {e}")
