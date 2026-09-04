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