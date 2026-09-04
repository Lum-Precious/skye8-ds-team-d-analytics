import streamlit as st
import plotly.express as px
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Pharmacy Stock Dashboard", page_icon=":pill:", layout="wide")

st.title(":pill: Pharmacy Stock Dashboard")
st.markdown('<style>div.block-container{padding-top:1rem;}</style>', unsafe_allow_html=True)

# ===== LOAD DATA =====
df = pd.read_csv('data/cleaned_stock.csv')
products = pd.read_csv('data/erp_products.csv')
branches = pd.read_csv('data/erp_branches.csv')

# Merge product info
df = df.merge(products[['product_code', 'product_name', 'category', 'reorder_level_packs', 'pack_size']], 
              on='product_code', how='left')

# Fill unmapped products
df['product_name'] = df['product_name'].fillna('Unknown Product')
df['category'] = df['category'].fillna('Uncategorized')

# Merge branch info
df = df.merge(branches[['branch_id', 'branch_name', 'region']], on='branch_id', how='left')

# Calculate stock in packs (for reorder comparison)
df['stock_packs'] = df['quantity_units'] / df['pack_size']

# ===== SIDEBAR FILTERS =====
st.sidebar.header("Choose your filter:")

# ---- TIME FILTER ----
st.sidebar.subheader("📅 Date Range")
st.sidebar.info("ℹ️ Date filter coming soon — data loaded from stock counts")

st.sidebar.divider()

# ---- OTHER FILTERS ----
# Region filter
region_options = df["region"].dropna().unique()
if len(region_options) > 0:
    region = st.sidebar.multiselect("Pick Region", region_options)
    if not region:
        df2 = df.copy()
    else:
        df2 = df[df["region"].isin(region)]
else:
    df2 = df.copy()
    st.sidebar.write("No regions available")

# Branch filter
branch_options = df2["branch_name"].dropna().unique()
if len(branch_options) > 0:
    branch = st.sidebar.multiselect("Pick Branch", branch_options)
    if not branch:
        df3 = df2.copy()
    else:
        df3 = df2[df2["branch_name"].isin(branch)]
else:
    df3 = df2.copy()

# Category filter
category_options = df3["category"].dropna().unique()
if len(category_options) > 0:
    category = st.sidebar.multiselect("Pick Category", category_options)
    if not category:
        filtered_df = df3.copy()
    else:
        filtered_df = df3[df3["category"].isin(category)]
else:
    filtered_df = df3.copy()

# ===== TOP METRICS =====
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("💰 Total Stock Value", f"{filtered_df['stock_value_xaf'].sum():,.0f} XAF")
with col2:
    st.metric("📦 Total Units in Stock", f"{filtered_df['quantity_units'].sum():,.0f}")
with col3:
    st.metric("🏷️ Number of Products", filtered_df['product_name'].nunique())

# ===== ATTENTION METRICS =====
st.subheader("⚠️ What Needs Your Attention")

# Low stock: below reorder level
low_stock = filtered_df[filtered_df['stock_packs'] < filtered_df['reorder_level_packs']]

# Overstock: more than 3x reorder level
overstock = filtered_df[filtered_df['stock_packs'] > (filtered_df['reorder_level_packs'] * 3)]

# Out of stock: zero units
out_of_stock = filtered_df[filtered_df['quantity_units'] == 0]

col4, col5, col6 = st.columns(3)
with col4:
    st.metric("🟡 Low Stock Items", len(low_stock['product_name'].unique()), 
              help="Products below reorder level")
with col5:
    st.metric("🔴 Out of Stock", len(out_of_stock['product_name'].unique()),
              help="Products with zero stock")
with col6:
    st.metric("🟠 Overstock Items", len(overstock['product_name'].unique()),
              help="Products above 3x reorder level")

# Show low stock table
with st.expander("🔽 View Low Stock Items"):
    if len(low_stock) > 0:
        st.write(low_stock[['branch_name', 'product_name', 'stock_packs', 'reorder_level_packs']].head(20))
    else:
        st.write("✅ No low stock items")

# Show out of stock table
with st.expander("🔴 View Out of Stock Items"):
    if len(out_of_stock) > 0:
        st.write(out_of_stock[['branch_name', 'product_name']].head(20))
    else:
        st.write("✅ No out of stock items")

# Show overstock table
with st.expander("🟠 View Overstock Items"):
    if len(overstock) > 0:
        st.write(overstock[['branch_name', 'product_name', 'stock_packs', 'reorder_level_packs']].head(20))
    else:
        st.write("✅ No overstock items")

# ===== CHARTS =====
col7, col8 = st.columns(2)

with col7:
    st.subheader("📊 Stock Value by Category")
    category_df = filtered_df.groupby("category")["stock_value_xaf"].sum().reset_index()
    if len(category_df) > 0:
        fig = px.bar(category_df, x="category", y="stock_value_xaf", 
                     text=category_df["stock_value_xaf"].apply(lambda x: f"{x:,.0f}"),
                     template="seaborn")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.write("No data available")

with col8:
    st.subheader("📊 Stock Value by Region")
    region_df = filtered_df.groupby("region")["stock_value_xaf"].sum().reset_index()
    if len(region_df) > 0:
        fig = px.pie(region_df, values="stock_value_xaf", names="region", hole=0.5)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.write("No data available")

# ===== TOP PRODUCTS =====
st.subheader("🏆 Top 10 Products by Stock Value")
top_products = filtered_df.groupby("product_name")["stock_value_xaf"].sum().reset_index()
top_products = top_products.sort_values("stock_value_xaf", ascending=False).head(10)
if len(top_products) > 0:
    fig = px.bar(top_products, x="product_name", y="stock_value_xaf",
                 text=top_products["stock_value_xaf"].apply(lambda x: f"{x:,.0f}"),
                 template="gridon")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.write("No data available")

# ===== BRANCH BREAKDOWN =====
st.subheader("🏪 Stock Value by Branch")
branch_df = filtered_df.groupby("branch_name")["stock_value_xaf"].sum().reset_index()
branch_df = branch_df.sort_values("stock_value_xaf", ascending=False)
if len(branch_df) > 0:
    fig = px.bar(branch_df, x="branch_name", y="stock_value_xaf",
                 text=branch_df["stock_value_xaf"].apply(lambda x: f"{x:,.0f}"),
                 template="seaborn")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.write("No data available")

# ===== DATA DOWNLOAD =====
with st.expander("📄 View Raw Data"):
    display_cols = ['branch_name', 'product_name', 'quantity_units', 'stock_value_xaf']
    available_cols = [col for col in display_cols if col in filtered_df.columns]
    if available_cols:
        st.write(filtered_df[available_cols].head(100))
        csv = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="pharmacy_stock.csv", mime="text/csv")
    else:
        st.write("No data columns available")