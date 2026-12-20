import streamlit as st
import pandas as pd
import plotly.express as px
import requests

from weather import get_weather, get_historical_weather
from risk_assessment import assess_winter_risk
from recommendations import get_recommendations


# Page Configuration
st.set_page_config(
    page_title="WinterReady",
    page_icon="❄️",
    layout="wide"
)


# Professional Dashboard Styling
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

h1, h2, h3 {
    color: #7dd3fc !important;
}

div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1e3a5f, #164e63);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #38bdf8;
    box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}

div[data-testid="stMetricValue"] {
    color: white;
}

.stButton button {
    background-color: #0284c7;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
}

.stButton button:hover {
    background-color: #0369a1;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# Application Title
st.title("❄️ WinterReady")
st.subheader("Smart Winter Safety Assistant")

st.write("Stay informed. Stay prepared. Stay safe.")

st.divider()


# Location Input
st.header("📍 Check Your Winter Conditions")

location = st.text_input(
    "Enter your city",
    placeholder="Example: Visakhapatnam"
)


# Fetch Weather
if st.button("Check Weather"):

    if location.strip():

        try:
            with st.spinner("Fetching live weather..."):
                weather_data = get_weather(location.strip())

            if weather_data:
                st.session_state.weather = weather_data

                st.success(
                    f"Weather information found for {weather_data['city']}"
                )

            else:
                st.error("City not found. Please try again.")

        except Exception as e:
            st.error(f"Unable to fetch weather: {e}")

    else:
        st.warning("Please enter your city.")


st.divider()


# Weather Dashboard
st.header("🌡️ Winter Weather Dashboard")

weather = st.session_state.get("weather")


if weather:

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🌡️ Temperature",
            f"{weather['temperature']} °C"
        )

    with col2:
        st.metric(
            "🤔 Feels Like",
            f"{weather['feels_like']} °C"
        )

    with col3:
        st.metric(
            "💨 Wind Speed",
            f"{weather['wind_speed']} km/h"
        )

    with col4:
        st.metric(
            "💧 Humidity",
            f"{weather['humidity']} %"
        )

else:
    st.info("Enter your city to view live weather.")


st.divider()


# Winter Risk Assessment
st.header("⚠️ Winter Risk Assessment")

if weather:

    risk, message = assess_winter_risk(
        weather["temperature"],
        weather["feels_like"],
        weather["wind_speed"]
    )

    if risk == "HIGH":
        st.error(f"🔴 HIGH RISK: {message}")

    elif risk == "MODERATE":
        st.warning(f"🟡 MODERATE RISK: {message}")

    else:
        st.success(f"🟢 LOW RISK: {message}")

    # Safety Recommendations
    st.header("🛡️ Safety Recommendations")

    recommendations = get_recommendations(risk)

    for item in recommendations:
        st.write("✅", item)

else:
    st.info("Check your weather to calculate winter risk.")


st.divider()


# Smart Weather Alerts
st.header("🚨 Smart Weather Alerts")

if weather:

    forecast = weather["forecast"]

    alerts = []

    for i in range(7):

        min_temp = forecast["temperature_2m_min"][i]
        rain = forecast["precipitation_probability_max"][i]

        if min_temp <= 5:
            alerts.append(
                f"🥶 Cold temperature expected on {forecast['time'][i]}"
            )

        if rain >= 70:
            alerts.append(
                f"🌧️ High rain probability on {forecast['time'][i]}"
            )

    if alerts:

        for alert in alerts:
            st.warning(alert)

    else:
        st.success("No major weather alerts for the next 7 days.")

else:
    st.info("Check weather to view smart alerts.")


st.divider()


# Weather Risk Summary
st.header("📋 Weather Risk Summary")

if weather:

    forecast = weather["forecast"]

    lowest_temp = min(forecast["temperature_2m_min"])
    highest_rain = max(forecast["precipitation_probability_max"])

    st.subheader("Your Weather Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Winter Risk", risk)

    with col2:
        st.metric(
            "Lowest Forecast Temperature",
            f"{lowest_temp} °C"
        )

    with col3:
        st.metric(
            "Highest Rain Probability",
            f"{highest_rain}%"
        )

    st.subheader("⚠️ Weather Warnings")

    if lowest_temp <= 5:
        st.warning("Cold weather expected during the next 7 days.")
    else:
        st.success("No severe cold temperature detected.")

    if highest_rain >= 70:
        st.warning("High probability of rain during the next 7 days.")
    else:
        st.success("No high rain probability detected.")

    st.subheader("🛡️ Suggested Precautions")

    if risk == "HIGH" or lowest_temp <= 5:
        st.write("✅ Wear warm clothing.")
        st.write("✅ Avoid unnecessary exposure to cold weather.")

    if highest_rain >= 70:
        st.write("✅ Carry an umbrella or raincoat.")

    st.write("✅ Check weather updates regularly.")

else:
    st.info("Check your city weather to view the risk summary.")


st.divider()


# 7-Day Weather Forecast
st.header("📅 7-Day Weather Forecast")

if weather:

    forecast = weather["forecast"]

    daily_risks = []

    for i in range(7):

        min_temp = forecast["temperature_2m_min"][i]
        rain = forecast["precipitation_probability_max"][i]

        if min_temp <= 0 or rain >= 80:
            daily_risks.append("🔴 HIGH")

        elif min_temp <= 5 or rain >= 50:
            daily_risks.append("🟡 MODERATE")

        else:
            daily_risks.append("🟢 LOW")


    # Weekly Risk Statistics
    st.subheader("📊 Weekly Risk Statistics")

    high_days = daily_risks.count("🔴 HIGH")
    moderate_days = daily_risks.count("🟡 MODERATE")
    low_days = daily_risks.count("🟢 LOW")

    if high_days >= 3:
        overall_risk = "🔴 HIGH"

    elif high_days > 0 or moderate_days > 0:
        overall_risk = "🟡 MODERATE"

    else:
        overall_risk = "🟢 LOW"

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🔴 High Risk Days", high_days)

    with col2:
        st.metric("🟡 Moderate Risk Days", moderate_days)

    with col3:
        st.metric("🟢 Low Risk Days", low_days)

    with col4:
        st.metric("📋 Overall Weekly Risk", overall_risk)


    # Forecast DataFrame
    forecast_df = pd.DataFrame({
        "Date": forecast["time"],
        "Maximum Temperature (°C)": forecast["temperature_2m_max"],
        "Minimum Temperature (°C)": forecast["temperature_2m_min"],
        "Rain Probability (%)": forecast["precipitation_probability_max"],
        "Daily Risk Level": daily_risks
    })

    st.dataframe(
        forecast_df,
        width="stretch",
        hide_index=True
    )


    # Download Weather Report
    st.subheader("📥 Download Weather Report")

    download_df = forecast_df.copy()

    download_df["Daily Risk Level"] = (
        download_df["Daily Risk Level"]
        .str.replace("🔴 ", "", regex=False)
        .str.replace("🟡 ", "", regex=False)
        .str.replace("🟢 ", "", regex=False)
    )

    csv_data = download_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="⬇️ Download Forecast Report",
        data=csv_data,
        file_name="WinterReady_Weather_Report.csv",
        mime="text/csv"
    )

else:
    st.info("Check your location to view the weather forecast.")


st.divider()


# 7-Day Temperature Visualization
st.header("📊 7-Day Temperature Trends")

if weather:

    forecast = weather["forecast"]

    graph_df = pd.DataFrame({
        "Date": forecast["time"],
        "Maximum Temperature": forecast["temperature_2m_max"],
        "Minimum Temperature": forecast["temperature_2m_min"]
    })

    fig = px.line(
        graph_df,
        x="Date",
        y=["Maximum Temperature", "Minimum Temperature"],
        markers=True,
        title="Temperature Changes Over 7 Days",
        labels={
            "value": "Temperature (°C)",
            "variable": "Temperature Type"
        }
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.info("Check your weather to view temperature trends.")
# ==========================================
# FEATURE 13: SMART WINTER ACTIVITY RECOMMENDATIONS
# ==========================================

if st.session_state.get("weather"):

    st.markdown("---")
    st.subheader("🎯 Smart Winter Activity Recommendations")

    weather = st.session_state.weather

    temperature = weather["temperature"]
    wind_speed = weather["wind_speed"]
    forecast = weather["forecast"]

    max_rain = max(forecast["precipitation_probability_max"])

    st.write("### Recommended Activities Based on Current Weather")

    if temperature <= 5:
        st.warning("🥶 Very cold weather detected!")

        activities = [
            "Indoor yoga and stretching",
            "Indoor fitness exercises",
            "Reading books",
            "Enjoy warm indoor activities",
            "Avoid unnecessary outdoor activities"
        ]

    elif max_rain >= 70:
        st.warning("🌧️ High chance of rain detected!")

        activities = [
            "Indoor games",
            "Reading books",
            "Watch educational videos",
            "Indoor exercise",
            "Avoid outdoor activities during rainfall"
        ]

    elif wind_speed >= 30:
        st.warning("💨 Strong winds detected!")

        activities = [
            "Indoor fitness exercises",
            "Reading and learning activities",
            "Indoor games",
            "Relaxing indoor activities",
            "Avoid exposed outdoor areas"
        ]

    elif temperature <= 15:
        st.info("🧥 Cool weather detected!")

        activities = [
            "Morning walking with warm clothing",
            "Outdoor fitness activities",
            "Cycling if conditions are safe",
            "Photography",
            "Light outdoor games"
        ]

    else:
        st.success("☀️ Weather is suitable for normal outdoor activities!")

        activities = [
            "Morning walking",
            "Outdoor games",
            "Cycling",
            "Gardening",
            "Photography"
        ]

    for activity in activities:
        st.markdown(f"✅ {activity}")

    st.caption(
        "Recommendations are based on current temperature, "
        "wind speed and forecast rain probability."
    )
    # ==========================================
# FEATURE 14: PERSONALIZED WEATHER NOTIFICATIONS
# ==========================================

if st.session_state.get("weather"):

    st.markdown("---")
    st.subheader("🔔 Personalized Weather Notifications")

    weather = st.session_state.weather

    temperature = weather["temperature"]
    feels_like = weather["feels_like"]
    wind_speed = weather["wind_speed"]
    forecast = weather["forecast"]

    max_rain = max(forecast["precipitation_probability_max"])

    notifications = []

    if temperature <= 5 or feels_like <= 0:
        notifications.append(
            ("🥶 Cold Weather Alert",
             "Very cold conditions detected. Wear warm clothing.")
        )

    if max_rain >= 70:
        notifications.append(
            ("🌧️ Rain Alert",
             "High chance of rain. Carry an umbrella when going outside.")
        )

    if wind_speed >= 30:
        notifications.append(
            ("💨 Strong Wind Alert",
             "Strong winds detected. Be careful outdoors.")
        )

    if temperature > 5 and max_rain < 70 and wind_speed < 30:
        notifications.append(
            ("☀️ Weather Update",
             "Weather conditions look suitable for normal outdoor activities.")
        )

    st.write("### Your Weather Notifications")

    for title, message in notifications:
        st.info(f"**{title}**\n\n{message}")

    st.caption(
        "Notifications are generated automatically using your current "
        "weather conditions and 7-day forecast."
    )
    # ==========================================
# FEATURE 15: MULTIPLE CITY WEATHER COMPARISON
# ==========================================

st.markdown("---")
st.subheader("🌍 Multiple City Weather Comparison")

st.write("Compare live weather conditions across different cities.")

city_input = st.text_input(
    "Enter city names separated by commas",
    placeholder="Example: Visakhapatnam, Hyderabad, Bengaluru"
)

if st.button("Compare Cities"):

    cities = [
        city.strip()
        for city in city_input.split(",")
        if city.strip()
    ]

    if len(cities) < 2:
        st.warning("Please enter at least two cities.")

    elif len(cities) > 5:
        st.warning("Please enter a maximum of five cities.")

    else:
        comparison_data = []

        with st.spinner("Fetching weather data..."):

            for city in cities:
                try:
                    city_weather = get_weather(city)

                    if city_weather:
                        comparison_data.append({
                            "City": city_weather["city"],
                            "Temperature (°C)": city_weather["temperature"],
                            "Feels Like (°C)": city_weather["feels_like"],
                            "Humidity (%)": city_weather["humidity"],
                            "Wind Speed (km/h)": city_weather["wind_speed"]
                        })

                except Exception:
                    st.warning(f"Unable to fetch weather for {city}.")

        if comparison_data:

            st.success("City weather comparison completed!")

            comparison_df = pd.DataFrame(comparison_data)

            st.dataframe(
                comparison_df,
                width="stretch",
                hide_index=True
        )
            st.markdown("### 🌡️ Temperature Comparison")

            st.bar_chart(
                comparison_df.set_index("City")["Temperature (°C)"]
            )

        else:
            st.error("No weather data found. Please check the city names.")
# ==========================================
# FEATURE 16: LOCATION-BASED WEATHER DETECTION
# ==========================================


st.markdown("---")
st.subheader("📍 Location-Based Weather Detection")

st.write("Automatically detect your approximate city and check its weather.")

if st.button("📍 Detect My Location"):

    try:
        with st.spinner("Detecting your location..."):

            location_response = requests.get(
                "https://ipwho.is/",
                timeout=10
            )

            location_response.raise_for_status()
            location_data = location_response.json()

            if not location_data.get("success"):
                st.error("Unable to detect your location.")
            
            else:
                detected_city = location_data.get("city")

                if not detected_city:
                    st.error("City information is unavailable.")

                else:
                    st.success(f"📍 Detected Location: {detected_city}")

                    location_weather = get_weather(
                        city=detected_city,
                        latitude=location_data.get("latitude"),
                        longitude=location_data.get("longitude")
                )

                    if location_weather:

                        st.markdown("### 🌤️ Your Local Weather")

                        col1, col2, col3, col4 = st.columns(4)

                        col1.metric(
                            "Temperature",
                            f"{location_weather['temperature']} °C"
                        )

                        col2.metric(
                            "Feels Like",
                            f"{location_weather['feels_like']} °C"
                        )

                        col3.metric(
                            "Humidity",
                            f"{location_weather['humidity']}%"
                        )

                        col4.metric(
                            "Wind Speed",
                            f"{location_weather['wind_speed']} km/h"
                        )

                    else:
                        st.error("Weather information is unavailable.")

    except requests.RequestException as e:
        st.error(f"Location detection failed: {e}")
# ==========================================
# FEATURE 17: SMART WINTER SAFETY ASSISTANT
# ==========================================

st.markdown("---")
st.subheader("🤖 WinterReady AI Safety Assistant")

st.write(
    "Ask questions about weather conditions and get "
    "personalized safety recommendations."
)

if st.session_state.get("weather"):

    weather = st.session_state.weather

    temperature = weather["temperature"]
    feels_like = weather["feels_like"]
    humidity = weather["humidity"]
    wind_speed = weather["wind_speed"]

    forecast = weather["forecast"]

    max_rain = max(
        forecast["precipitation_probability_max"]
    )

    question = st.text_input(
        "💬 Ask your weather safety question",
        placeholder="Example: Is it safe to go outside?"
    )

    if st.button("Get Safety Advice", key="winter_ai_button"):

        if question.strip():

            q = question.lower()

            st.markdown("### 💡 WinterReady Assistant")

            if any(word in q for word in ["cold", "temperature", "wear", "clothes"]):

                if temperature <= 5:
                    answer = "Very cold conditions detected. Wear multiple warm layers and cover exposed skin."

                elif temperature <= 15:
                    answer = "Cool weather detected. Carry a jacket and wear comfortable clothing."

                else:
                    answer = "The current temperature is relatively warm. Lightweight, comfortable clothing should be suitable."

            elif any(word in q for word in ["rain", "umbrella", "raining"]):

                if max_rain >= 70:
                    answer = "There is a high chance of rain in the forecast. Carry an umbrella and check conditions before going outside."

                else:
                    answer = "The forecast currently shows a relatively low chance of rain. Keep checking weather updates."

            elif any(word in q for word in ["wind", "breeze"]):

                if wind_speed >= 30:
                    answer = "Strong winds are detected. Avoid exposed outdoor areas and be careful around trees and loose objects."

                else:
                    answer = "Wind speed is currently not particularly high. Normal outdoor precautions are sufficient."

            elif any(word in q for word in ["outside", "outdoor", "safe", "go out"]):

                if temperature <= 5 or wind_speed >= 30 or max_rain >= 70:
                    answer = "Take precautions before going outside. Check local weather updates and avoid exposed areas during severe conditions."

                else:
                    answer = "Current weather conditions appear suitable for normal outdoor activities. Stay hydrated and check the forecast."

            elif any(word in q for word in ["humidity", "health", "hydration"]):

                answer = f"Current humidity is {humidity}%. Stay hydrated and maintain comfortable surroundings."

            elif any(word in q for word in ["precaution", "care", "protect"]):

                answer = "Monitor weather updates, dress appropriately, stay hydrated and avoid unnecessary exposure during severe weather."

            else:
                answer = "I can help with questions about temperature, clothing, rain, wind, outdoor safety and weather precautions. Please try asking about one of these topics."

            st.info(answer)

            with st.expander("🌤️ Current Weather Context"):
                st.write(f"Temperature: {temperature} °C")
                st.write(f"Feels Like: {feels_like} °C")
                st.write(f"Humidity: {humidity}%")
                st.write(f"Wind Speed: {wind_speed} km/h")
                st.write(f"Maximum Rain Probability: {max_rain}%")

        else:
            st.warning("Please enter a question first.")

else:
    st.info("Please check your city weather first to use the Safety Assistant.")
# ==========================================
# FEATURE 18: HISTORICAL WEATHER ANALYSIS
# ==========================================

st.markdown("---")
st.subheader("📊 Historical Weather Analysis")

st.write(
    "Analyze the previous 7 days of temperature and rainfall data."
)

if st.session_state.get("weather"):

    historical_city = st.session_state.weather["city"]

    if st.button("📊 Analyze Historical Weather"):

        try:
            with st.spinner("Fetching historical weather data..."):

                history = get_historical_weather(historical_city)

            if history:

                history_df = pd.DataFrame({
                    "Date": history["time"],
                    "Maximum Temperature (°C)": history["temperature_2m_max"],
                    "Minimum Temperature (°C)": history["temperature_2m_min"],
                    "Rainfall (mm)": history["precipitation_sum"]
                })

                st.success(
                    f"Historical weather analysis for {historical_city}"
                )

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Average Temperature",
                    f"{history_df['Maximum Temperature (°C)'].mean():.1f} °C"
                )

                col2.metric(
                    "Highest Temperature",
                    f"{history_df['Maximum Temperature (°C)'].max():.1f} °C"
                )

                col3.metric(
                    "Lowest Temperature",
                    f"{history_df['Minimum Temperature (°C)'].min():.1f} °C"
                )

                st.markdown("### 🌡️ Historical Temperature Trends")

                st.line_chart(
                    history_df.set_index("Date")[
                        [
                            "Maximum Temperature (°C)",
                            "Minimum Temperature (°C)"
                        ]
                    ],
                    width="stretch"
                )

                st.markdown("### 🌧️ Historical Rainfall")

                st.bar_chart(
                    history_df.set_index("Date")["Rainfall (mm)"],
                    width="stretch"
                )

                st.markdown("### 📋 Historical Weather Records")

                st.dataframe(
                    history_df,
                    width="stretch",
                    hide_index=True
                )

                csv_history = history_df.to_csv(
                    index=False
                ).encode("utf-8-sig")

                st.download_button(
                    "⬇️ Download Historical Report",
                    data=csv_history,
                    file_name="WinterReady_Historical_Report.csv",
                    mime="text/csv"
                )

            else:
                st.warning("No historical weather data available.")

        except Exception as e:
            st.error(f"Unable to analyze historical weather: {e}")

else:
    st.info("Please check your city weather first.")
# Feature 19: Severe Weather Warning System

st.markdown("---")
st.header("🚨 Severe Weather Warning System")

if "weather" in st.session_state:

    weather_data = st.session_state.weather
    forecast = weather_data["forecast"]

    warnings = []

    # Temperature warning
    max_temp = max(forecast["temperature_2m_max"])
    min_temp = min(forecast["temperature_2m_min"])

    if max_temp >= 40:
        warnings.append(
            ("HIGH", "Extreme heat expected. Avoid prolonged outdoor exposure.")
        )

    if min_temp <= 0:
        warnings.append(
            ("HIGH", "Freezing temperatures expected. Wear warm clothing.")
        )

    # Rain warning
    max_rain = max(forecast["precipitation_probability_max"])

    if max_rain >= 80:
        warnings.append(
            ("HIGH", "Heavy rainfall is possible. Be alert for waterlogging.")
        )

    # Wind warning
    wind_speed = weather_data["wind_speed"]

    if wind_speed >= 40:
        warnings.append(
            ("HIGH", "Strong winds detected. Avoid unsafe outdoor activities.")
        )

    # Display warnings
    if warnings:
        for level, message in warnings:
            st.error(f"🔴 {level} WARNING: {message}")

    else:
        st.success("✅ No severe weather indicators detected.")

    st.caption(
        "Note: These are app-defined demonstration thresholds, "
        "not official meteorological warnings."
    )

else:
    st.info("Please check the weather for a city first.")
# Feature 20: Multilingual Safety Assistant

st.markdown("---")
st.header("🌐 Multilingual Safety Assistant")

language = st.selectbox(
    "Choose Your Language",
    ["English", "తెలుగు", "हिन्दी"]
)

user_question = st.text_input(
    "Ask your winter safety question:",
    key="multilingual_question"
)

if st.button("Get Safety Advice", key="multilingual_advice"):

    if user_question.strip():

        question = user_question.lower()

        if language == "English":

            if any(word in question for word in ["cold", "winter", "clothes", "clothing"]):
                answer = "Wear warm clothes and use multiple layers to protect yourself from cold."

            elif any(word in question for word in ["rain", "umbrella"]):
                answer = "Carry an umbrella and check the rainfall forecast before going outside."

            elif any(word in question for word in ["wind", "storm"]):
                answer = "Avoid exposed areas during strong winds and stay in a safe place."

            elif any(word in question for word in ["health", "safety", "precaution"]):
                answer = "Stay hydrated, dress appropriately, and follow local weather advisories."

            else:
                answer = "Stay updated with weather conditions and follow suitable safety precautions."

        elif language == "తెలుగు":

            if any(word in question for word in ["cold", "winter", "చలి", "దుస్తులు"]):
                answer = "చలి నుంచి రక్షణ పొందడానికి వెచ్చని దుస్తులు ధరించండి. అవసరమైతే రెండు మూడు పొరల దుస్తులు వేసుకోండి."

            elif any(word in question for word in ["rain", "వర్షం", "umbrella", "గొడుగు"]):
                answer = "బయటకు వెళ్లేటప్పుడు గొడుగు తీసుకెళ్లండి. వర్ష సూచనలను ముందుగా పరిశీలించండి."

            elif any(word in question for word in ["wind", "గాలి", "storm", "తుఫాను"]):
                answer = "బలమైన గాలులు వీచేటప్పుడు బయటకు వెళ్లకుండా సురక్షితమైన ప్రదేశంలో ఉండండి."

            elif any(word in question for word in ["health", "safety", "ఆరోగ్యం", "జాగ్రత్త"]):
                answer = "తగినంత నీరు తాగండి, వాతావరణానికి అనుగుణంగా దుస్తులు ధరించండి మరియు వాతావరణ సూచనలను పాటించండి."

            else:
                answer = "వాతావరణ పరిస్థితులను ఎప్పటికప్పుడు గమనించండి. అవసరమైన భద్రతా జాగ్రత్తలు తీసుకోండి."

        else:

            if any(word in question for word in ["cold", "winter", "ठंड", "कपड़े"]):
                answer = "ठंड से बचने के लिए गर्म कपड़े पहनें। जरूरत पड़ने पर कपड़ों की कई परतें पहनें।"

            elif any(word in question for word in ["rain", "बारिश", "umbrella", "छाता"]):
                answer = "बाहर जाते समय छाता साथ रखें और बारिश के पूर्वानुमान की जाँच करें।"

            elif any(word in question for word in ["wind", "हवा", "storm", "तूफान"]):
                answer = "तेज हवाओं के दौरान बाहर जाने से बचें और सुरक्षित स्थान पर रहें।"

            elif any(word in question for word in ["health", "safety", "स्वास्थ्य", "सुरक्षा"]):
                answer = "पर्याप्त पानी पिएँ, मौसम के अनुसार कपड़े पहनें और मौसम संबंधी चेतावनियों का पालन करें।"

            else:
                answer = "मौसम की जानकारी नियमित रूप से देखते रहें और आवश्यक सुरक्षा सावधानियाँ अपनाएँ।"
        st.success(answer)

else:
    st.warning("Please enter a question.")