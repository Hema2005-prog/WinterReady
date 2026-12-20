def assess_winter_risk(temperature, feels_like, wind_speed):

    if (
        temperature <= 0
        or feels_like <= -5
        or (temperature <= 5 and wind_speed >= 30)
    ):
        return "HIGH", "Severe cold conditions. Take extra precautions."

    elif (
        temperature <= 10
        or feels_like <= 5
        or (temperature <= 15 and wind_speed >= 30)
    ):
        return "MODERATE", "Cold conditions. Wear appropriate warm clothing."

    else:
        return "LOW", "No significant cold-weather risk detected."