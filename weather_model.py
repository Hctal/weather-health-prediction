import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib
import os

df = pd.read_csv('data/weather_data.csv')
df['day'] = pd.to_datetime(df['date']).dt.dayofyear
X = df[['day']]
y_temp = df['temp']
y_humidity = df['humidity']
y_rainfall = df['rainfall']

model_temp = RandomForestRegressor().fit(X, y_temp)
model_humidity = RandomForestRegressor().fit(X, y_humidity)
model_rainfall = RandomForestRegressor().fit(X, y_rainfall)

os.makedirs('models', exist_ok=True)
joblib.dump(model_temp, 'models/model_temp.pkl')
joblib.dump(model_humidity, 'models/model_humidity.pkl')
joblib.dump(model_rainfall, 'models/model_rainfall.pkl')