
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv('../data/raw/customer_transactions.csv')

# RFM table
rfm = df.groupby('CustomerID').agg({
    'Recency': 'mean',
    'Frequency': 'sum',
    'Monetary': 'sum'
})

# Scaling
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm)

# KMeans clustering
kmeans = KMeans(n_clusters=4, random_state=42)
rfm['Segment'] = kmeans.fit_predict(rfm_scaled)

# Segment labels
segment_map = {
    0: 'Champions',
    1: 'Loyal',
    2: 'At Risk',
    3: 'New Customers'
}
rfm['Segment_Name'] = rfm['Segment'].map(segment_map)

# Save output
rfm.to_csv('../data/processed/customer_segments.csv')

print(rfm.head())
