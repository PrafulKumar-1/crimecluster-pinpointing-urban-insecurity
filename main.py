import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# Generate synthetic crime data
np.random.seed(42)
num_crimes = 200

# Define geographic boundaries (latitude and longitude)
min_latitude = 34.0
max_latitude = 34.2
min_longitude = -118.4
max_longitude = -118.2

# Create random latitude and longitude coordinates
latitude = np.random.uniform(min_latitude, max_latitude, num_crimes)
longitude = np.random.uniform(min_longitude, max_longitude, num_crimes)

# Create random timestamps within the last month
end_date = datetime.now()
start_date = end_date - timedelta(days=30)
time_deltas = np.random.uniform(0, (end_date - start_date).total_seconds(), num_crimes)
timestamps = [start_date + timedelta(seconds=t) for t in time_deltas]

# Create a Pandas DataFrame
crime_data = pd.DataFrame({
    'latitude': latitude,
    'longitude': longitude,
    'timestamp': timestamps
})

# Convert timestamp to datetime objects if it's not already
crime_data['timestamp'] = pd.to_datetime(crime_data['timestamp'])

# Feature Engineering (example: hour of day)
crime_data['hour'] = crime_data['timestamp'].dt.hour

# DBSCAN Clustering
# Convert latitude and longitude to a NumPy array
coords = crime_data[['latitude', 'longitude']].values

# Define DBSCAN parameters
epsilon = 0.005  # Radius for neighborhood search (adjust as needed)
min_samples = 5   # Minimum number of points to form a cluster (adjust as needed)

# Perform DBSCAN clustering
dbscan = DBSCAN(eps=epsilon, min_samples=min_samples)
clusters = dbscan.fit_predict(coords)

# Add cluster labels to the DataFrame
crime_data['cluster'] = clusters

# Visualize the clusters
plt.figure(figsize=(10, 8))
sns.scatterplot(x='longitude', y='latitude', hue='cluster', data=crime_data, palette='viridis')
plt.title('Crime Hotspot Analysis using DBSCAN')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

# Analyze cluster characteristics (example: number of crimes per cluster)
cluster_counts = crime_data['cluster'].value_counts()
print("\nCluster Counts:\n", cluster_counts)

# Temporal Analysis (example: crime frequency by hour)
hourly_crime = crime_data.groupby('hour').size()
print("\nHourly Crime Frequency:\n", hourly_crime)

# Visualize hourly crime frequency
plt.figure(figsize=(10, 6))
hourly_crime.plot(kind='bar')
plt.title('Crime Frequency by Hour of Day')
plt.xlabel('Hour of Day')
plt.ylabel('Number of Crimes')
plt.show()

# Identify potential hotspots (clusters with high crime density)
hotspot_clusters = cluster_counts[cluster_counts > min_samples].index.tolist() #Clusters with more crimes than min_samples
print("\nIdentified Hotspot Clusters:", hotspot_clusters)