
import pandas as pd

# Load raw event data
df = pd.read_csv('../data/raw/user_events.csv', parse_dates=['timestamp'])

# Create date column
df['event_date'] = df['timestamp'].dt.date

# Daily aggregation
daily_metrics = df.groupby('event_date').agg(
    total_events=('event_id', 'count'),
    active_users=('user_id', 'nunique'),
    purchases=('event_type', lambda x: (x == 'purchase').sum())
).reset_index()

# Save processed data
daily_metrics.to_csv('../data/processed/daily_engagement_metrics.csv', index=False)

print(daily_metrics.head())
