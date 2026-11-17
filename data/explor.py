import pandas as pd

# loading the five sources
branches = pd.read_csv('data/erp_branches.csv')
products = pd.read_csv('data/erp_products.csv')
pos = pd.read_csv('data/pos_sales.csv')
stock = pd.read_csv('data/stock_counts.csv')
deliveries = pd.read_csv('data/supplier_deliveries.csv')

# quick look at each
print("=== BRANCHES ===")
print(branches.head())
print(branches.columns)
print(branches.shape)

print("\n=== PRODUCTS ===")
print(products.head())
print(products.columns)
print(products.shape)

print("\n=== POS ===")
print(pos.head())
print(pos.columns)
print(pos.shape)

print("\n=== STOCK COUNTS ===")
print(stock.head())
print(stock.columns)
print(stock.shape)

print("\n=== DELIVERIES ===")
print(deliveries.head())
print(deliveries.columns)
print(deliveries.shape)

# temp mapping for branches — hardcoded for the prototype
# will replace with Intern A's master when ready
branch_map = {
    'Bda Commercial Avenue': 'PH-01',
    'BAMENDA COMM. AVENUE': 'PH-01',
    'Bamenda  Commercial Avenue': 'PH-01',
    'Bamenda Commercial Ave': 'PH-01',
    'Bamenda Food Mkt': 'PH-02',
    'Bda Food Market': 'PH-02',
    'BAMENDA FOOD MARKET': 'PH-02',
    'Nkwen': 'PH-03',
    'Nkwen Jnc': 'PH-03',
    'NKWEN JUNCTION': 'PH-03',
    'Bafoussam Marche A': 'PH-04',
    'Bafoussam MarcheA': 'PH-04',
    'BAFOUSSAM MARCHE A': 'PH-04',
    'Douala Akwa': 'PH-06',
    'DOUALA AKWA': 'PH-06',
    'Dla Akwa': 'PH-06',
    'Douala Bonapriso': 'PH-07',
    'DLA BONAPRISO': 'PH-07',
    'Bonapriso': 'PH-07',
    'Douala Ndokoti': 'PH-08',
    'NDOKOTI': 'PH-08',
    'Dla Ndokoti': 'PH-08',
    'YDE BASTOS': 'PH-09',
    'Bastos': 'PH-09',
    'Yaounde Bastos': 'PH-09',
    'YDE MVAN': 'PH-10',
    'Mvan': 'PH-10',
    'Yaounde Mvan': 'PH-10',
    'Etoudi': 'PH-11',
    'Yaounde Etoudi': 'PH-11',
    'YDE ETOUDI': 'PH-11',
    'Buea Molyko': 'PH-12',
    'Molyko': 'PH-12',
    'BUEA MOLYKO': 'PH-12',
    'KUMBA FIANGO': 'PH-14',
    'Kumba Fiango': 'PH-14',
    'Fiango': 'PH-14',
    'NGAOUNDERE CENTRE': 'PH-16',
    'Ngdere Centre': 'PH-16',
    'Ngaoundere Centre': 'PH-16',
    'Plateau': 'PH-15',
    'GAROUA PLATEAU': 'PH-15',
    'Garoua Plateau': 'PH-15',
    'DSCHANG CAMPUS': 'PH-05',
    'Dschang Campus': 'PH-05',
    'Dschang Univ': 'PH-05',
    'Down Beach': 'PH-13',
    'Limbe Down Beach': 'PH-13',
    'LIMBE DOWN BEACH': 'PH-13',
}

# apply mapping
stock['branch_id'] = stock['branch'].map(branch_map)

# quick check — should be empty
print("\n=== UNMAPPED BRANCHES (should be empty) ===")
print(stock[stock['branch_id'].isna()]['branch'].unique())

# check product name variations in stock counts
print("\n=== PRODUCT NAME VARIATIONS IN STOCK (first 20) ===")
print(stock['item_description'].unique()[:20])

print("\n=== PRODUCT NAMES FROM ERP ===")
print(products['product_name'].values)

# temp product mapping — hardcoded for prototype
# maps stock descriptions to ERP product codes
product_map = {
    'Ranitidine 150mg Tablets': 'SKU1017',
    'Artemether-Lumefantrine  20/120mg  Tablet': 'SKU1007',
    'Amoxicillin 250mg Capsules': 'SKU1038',
    'ORS Sachet  20.5g  Sachet': 'SKU1018',
    'Ferrous Sulphate 200mg Tablets': 'SKU1024',
    'Ceftriaxone': 'SKU1033',
    'multivitamin -': 'SKU1027',
    'Povidone Iodine': 'SKU1031',
    'artesunate 60mg': 'SKU1008',
    'Coartem': 'SKU1010',
    'doxycycline 100mg': 'SKU1035',
    'Erythromycin 250mg Tablets': 'SKU1036',
    'Cetirizine 10mg Tablets': 'SKU1021',
    'QUININE 300MG TABLETS': 'SKU1009',
    'AMOXICILLIN 500MG CAPSULES': 'SKU1003',
    'Paracetamol 500mg': 'SKU1001',
    'Loratadine 10mg Tablets': 'SKU1022',
    'Gentamicin 80mg Injections': 'SKU1034',
    'Vitamin C 500mg Tablets': 'SKU1026',
    'Metformin 500mg Tablets': 'SKU1012',
    # add more as needed — will check unmapped below
}

# apply mapping
stock['product_code'] = stock['item_description'].map(product_map)

# check unmapped
print("\n=== UNMAPPED PRODUCTS (first 20) ===")
unmapped = stock[stock['product_code'].isna()]['item_description'].unique()
print(unmapped[:20])
print(f"\nTotal unmapped: {len(unmapped)}")

# check unit variations
print("\n=== UNIT VARIATIONS ===")
print("Stock count units:")
print(stock['quantity_unit'].unique())

print("\nDelivery units:")
print(deliveries[['cartons', 'units_per_carton']].head())

# check pack sizes from ERP
print("\nPack sizes from ERP:")
print(products[['product_code', 'product_name', 'pack_size']].head(10))

# ===== UNIT HANDLING =====
# merge pack sizes into stock data
stock_with_packs = stock.merge(
    products[['product_code', 'pack_size']],
    on='product_code',
    how='left'
)

# convert stock quantity to units
def convert_to_units(row):
    if pd.isna(row['product_code']):
        return None  # unmapped product
    if row['quantity_unit'] == 'packs':
        return row['quantity'] * row['pack_size']
    else:  # already in units
        return row['quantity']

stock_with_packs['quantity_units'] = stock_with_packs.apply(convert_to_units, axis=1)

# check results
print("\n=== UNIT CONVERSION RESULTS ===")
print(stock_with_packs[['item_description', 'quantity', 'quantity_unit', 'pack_size', 'quantity_units']].head(10))

# check for nulls (unmapped products)
null_units = stock_with_packs['quantity_units'].isna().sum()
print(f"\nRows with null units (unmapped products): {null_units}")

# ===== DATE HANDLING =====
print("\n=== DATE FORMATS ===")
print("Stock counted_on sample:")
print(stock['counted_on'].head(10))

print("\nPOS sold_on sample:")
print(pos['sold_on'].head(10))

print("\nDeliveries delivered_on sample:")
print(deliveries['delivered_on'].head(10))

# ===== DATE PARSING =====
from dateutil import parser

def parse_date_robust(date_str):
    try:
        return pd.to_datetime(date_str, dayfirst=True)
    except:
        try:
            return pd.to_datetime(date_str)
        except:
            return None

# Apply to all date columns
stock['counted_on_parsed'] = stock['counted_on'].apply(parse_date_robust)
pos['sold_on_parsed'] = pos['sold_on'].apply(parse_date_robust)
deliveries['delivered_on_parsed'] = deliveries['delivered_on'].apply(parse_date_robust)

print("\n=== PARSED DATES ===")
print("Stock sample:")
print(stock[['counted_on', 'counted_on_parsed']].head(5))

print("\nPOS sample:")
print(pos[['sold_on', 'sold_on_parsed']].head(5))

print("\nDeliveries sample:")
print(deliveries[['delivered_on', 'delivered_on_parsed']].head(5))

# check for parsing failures
print(f"\nStock parse failures: {stock['counted_on_parsed'].isna().sum()}")
print(f"POS parse failures: {pos['sold_on_parsed'].isna().sum()}")
print(f"Deliveries parse failures: {deliveries['delivered_on_parsed'].isna().sum()}")

# ===== POS PRODUCT RESOLUTION =====
print("\n=== POS REF TYPES ===")
print(pos['ref_type'].value_counts())

print("\n=== POS REF SAMPLES ===")
print(pos[['product_ref', 'ref_type']].head(10))

# ===== POS PRODUCT RESOLUTION =====
print("\n=== POS REF TYPES ===")
print(pos['ref_type'].value_counts())

print("\n=== POS REF SAMPLES ===")
print(pos[['product_ref', 'ref_type']].head(10))

# ===== CHECK FOR RETIRED CODES =====
# Get all valid ERP codes
valid_codes = set(products['product_code'].unique())

# Check POS codes against valid codes
pos_codes = pos[pos['ref_type'] == 'code']['product_ref'].unique()
invalid_codes = [c for c in pos_codes if c not in valid_codes]

print(f"\n=== RETIRED CODES ===")
print(f"Total unique POS codes: {len(pos_codes)}")
print(f"Invalid (retired) codes: {len(invalid_codes)}")
print(f"First 10 invalid codes: {invalid_codes[:10]}")