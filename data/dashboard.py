import pandas as pd

# load data
branches = pd.read_csv('data/erp_branches.csv')
products = pd.read_csv('data/erp_products.csv')
pos = pd.read_csv('data/pos_sales.csv')
stock = pd.read_csv('data/stock_counts.csv')
deliveries = pd.read_csv('data/supplier_deliveries.csv')

# branch mapping (your existing map)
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

# apply branch mapping
stock['branch_id'] = stock['branch'].map(branch_map)

# product mapping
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
    'paracetamol 1000mg': 'SKU1037',
    'metformin 850mg': 'SKU1039',
    'Azithromycin  250mg  Tablet': 'SKU1006',
    'loratadine 10mg': 'SKU1022',
    'COARTEM 80/480MG TABLETS': 'SKU1010',
    'ORS Sachet 20.5g': 'SKU1018',
    'Chlorhexidine 0.05% Solutions': 'SKU1030',
    'Cetirizine 10mg': 'SKU1021',
    'Metronidazole  400mg  Tablet': 'SKU1005',
    'Povidone Iodine 10%': 'SKU1031',
    'Insulin Isophane 100IU/ml Injections': 'SKU1032',
    'PARACETAMOL 500MG TABLETS': 'SKU1001',
    'Cetirizine 5mg': 'SKU1040',
    'Ceftriaxone 1g Injections': 'SKU1033',
    'hydrochlorothiazide 25mg': 'SKU1015',
    'Multivitamin Tablets': 'SKU1027',
    'Ranitidine': 'SKU1017',
    'Artesunate 60mg': 'SKU1008',
    'PARACETAMOL 1000MG TABLETS': 'SKU1037',
    'folic acid 5mg': 'SKU1025',
}

stock['product_code'] = stock['item_description'].map(product_map)

# merge product info
stock = stock.merge(
    products[['product_code', 'pack_size', 'unit_price_xaf']],
    on='product_code',
    how='left'
)

# unit conversion
def convert_to_units(row):
    if row['quantity_unit'] == 'packs' and pd.notna(row['pack_size']):
        return row['quantity'] * row['pack_size']
    else:
        return row['quantity']

stock['quantity_units'] = stock.apply(convert_to_units, axis=1)
stock['quantity_units'] = stock['quantity_units'].fillna(stock['quantity'])

# calculate stock value
stock['stock_value_xaf'] = stock['quantity_units'] * stock['unit_price_xaf']

# final dataset for dashboard
dashboard_data = stock[['branch_id', 'product_code', 'quantity_units', 'stock_value_xaf']].copy()

print("=== DASHBOARD DATA READY ===")
print(f"Total rows: {len(dashboard_data)}")
print(f"Total stock value: {dashboard_data['stock_value_xaf'].sum():,.0f} XAF")
print(dashboard_data.head())

dashboard_data.to_csv('data/cleaned_stock.csv', index=False)
print("Saved cleaned data to data/cleaned_stock.csv")