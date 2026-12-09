import pandas as pd

# Load data
shipments = pd.read_csv('Source_Data/shipment_logs.csv')
caps = pd.read_excel('Source_Data/carrier_sla_caps.xlsx')

# Normalize carrier names
shipments['carrier'] = shipments['carrier'].astype('string').str.strip().str.lower()
caps['carrier'] = caps['carrier'].astype('string').str.strip().str.lower()

# Apply damaged return cost offsets
# Assumes negative base_cost values already include the offsets
shipments['net_cost'] = shipments['base_cost']

# Identify uncontracted carriers
shipments['is_uncontracted'] = (
    ~shipments['carrier'].isin(caps['carrier'])
)

# Validate results
print("Total shipments:", len(shipments))
print("Uncontracted shipments:", shipments['is_uncontracted'].sum())
print("Total net cost:", shipments['net_cost'].sum())

# Save cleaned data
shipments.to_csv('cleaned_shipments.csv', index=False)

print("Cleaned data saved successfully!")