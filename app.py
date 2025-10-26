from flask import Flask, render_template, request
import joblib
import pandas as pd
from health_mapper import map_weather_to_disease

app = Flask(__name__)
model_temp = joblib.load('models/model_temp.pkl')
model_humidity = joblib.load('models/model_humidity.pkl')
model_rainfall = joblib.load('models/model_rainfall.pkl')

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        month = int(request.form['month'])
        day = int(request.form['day'])
        # Convert month and day to day of year
        date = pd.Timestamp(2025, month, day)
        day_of_year = date.dayofyear
        input_data = pd.DataFrame({'day': [day_of_year]})
        temp = model_temp.predict(input_data)[0]
        humidity = model_humidity.predict(input_data)[0]
        rainfall = model_rainfall.predict(input_data)[0]
        risks = map_weather_to_disease(temp, humidity, rainfall)
        return render_template('results.html', temp=temp, humidity=humidity, rainfall=rainfall, risks=risks, date=date)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)