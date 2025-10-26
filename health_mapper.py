def map_weather_to_disease(temp, humidity, rainfall):
    risks = []
    if rainfall > 20:
        risks.append("Flu, Cold, Fever")
    if temp > 35:
        risks.append("Dehydration, Heat Stroke")
    if humidity > 80:
        risks.append("Skin Infections, Mold Allergies")
    return risks