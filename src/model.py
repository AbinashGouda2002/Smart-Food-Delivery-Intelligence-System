import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
from math import radians, sin, cos, sqrt, atan2

# Haversine function
def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c

# Load data
df = pd.read_csv("data/advanced_delivery_data.csv")

# Encode traffic
le = LabelEncoder()
df['traffic_level'] = le.fit_transform(df['traffic_level'])

# Add geo distance
df['geo_distance'] = df.apply(lambda row: haversine(
    row['user_lat'], row['user_lon'],
    row['rest_lat'], row['rest_lon']
), axis=1)

# Features
X = df[['distance_km', 'traffic_level', 'prep_time_min', 'geo_distance']]
y = df['wrong_address']

# Train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save
pickle.dump((model, le), open("model.pkl", "wb"))

print("✅ Advanced Model Ready")