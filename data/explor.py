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