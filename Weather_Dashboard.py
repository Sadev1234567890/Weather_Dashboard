import streamlit as st
import pandas as pd
import requests

st.header("Weather Dashboard") 
st.write("Welcome to the weather dashboard, designed to give you the most accurate weather information in the world. This dashboard is designed to provide you with real-time weather updates, forecasts, and other important weather-related data.") 
st.write("Built using Streamlit, this dashboard is easy to use and provides a user-friendly interface for accessing weather information. Whether you're planning a trip, checking the weather for your daily commute, or just curious about the weather in your area, this dashboard has you covered.")


locations = {
    "Sri Lanka(Colombo)": {"latitude": 6.927079, "longitude": 79.861244, "code": "LK"},
    "Russia(Moscow)": {"latitude": 55.755825, "longitude": 37.617298, "code": "RU"},
    "Australia(Sydney)": {"latitude": -33.868820, "longitude": 151.209290, "code": "AU"},
    "India(Delhi)": {"latitude": 28.613939, "longitude": 77.209023, "code": "IN"},
    "China(Beijing)": {"latitude": 39.904202, "longitude": 116.407394, "code": "CN"},
    "Japan(Tokyo)": {"latitude": 35.689487, "longitude": 139.691711, "code": "JP"},
    "Brazil(Rio de Janeiro)": {"latitude": -22.906847, "longitude": -43.172897, "code": "BR"},
    "Canada(Toronto)": {"latitude": 43.653225, "longitude": -79.383186, "code": "CA"},
    "Germany(Berlin)": {"latitude": 52.520008, "longitude": 13.404954, "code": "DE"},
    "France(Paris)": {"latitude": 48.856613, "longitude": 2.352222, "code": "FR"},
    "Italy(Rome)": {"latitude": 41.902782, "longitude": 12.496366, "code": "IT"},
    "Spain(Madrid)": {"latitude": 40.416775, "longitude": -3.703790, "code": "ES"},
    "Mexico(Mexico City)": {"latitude": 19.432608, "longitude": -99.133209, "code": "MX"},
    "South Africa(Johannesburg)": {"latitude": -26.204103, "longitude": 28.047305, "code": "ZA"},
    "Egypt(Cairo)": {"latitude": 30.044420, "longitude": 31.235712, "code": "EG"},
    "Turkey(Istanbul)": {"latitude": 41.008238, "longitude": 28.978359, "code": "TR"},
    "Saudi Arabia(Riyadh)": {"latitude": 24.713552, "longitude": 46.675297, "code": "SA"},
    "United Arab Emirates(Dubai)": {"latitude": 25.276987, "longitude": 55.296249, "code": "AE"},
    "Singapore(Singapore)": {"latitude": 1.352083, "longitude": 103.819836, "code": "SG"},
    "Malaysia(Kuala Lumpur)": {"latitude": 3.139003, "longitude": 101.686855, "code": "MY"},
    "Indonesia(Jakarta)": {"latitude": -6.208763, "longitude": 106.845599, "code": "ID"},
    "Thailand(Bangkok)": {"latitude": 13.756331, "longitude": 100.501765, "code": "TH"},
    "Vietnam(Hanoi)": {"latitude": 21.028511, "longitude": 105.804817, "code": "VN"},
    "Philippines(Manila)": {"latitude": 14.599512, "longitude": 120.984222, "code": "PH"},
    "New Zealand(Auckland)": {"latitude": -36.848461, "longitude": 174.763336, "code": "NZ"},
    "United Kingdom(London)": {"latitude": 51.507351, "longitude": -0.127758, "code": "GB"},
    "United States(New York)": {"latitude": 40.712776, "longitude": -74.005974, "code": "US"},
    "Argentina(Buenos Aires)": {"latitude": -34.603722, "longitude": -58.381592, "code": "AR"},
    "Chile(Santiago)": {"latitude": -33.448891, "longitude": -70.669266, "code": "CL"},
}



# with st.sidebar:
st.sidebar.header("Location Configuration")
countries = st.sidebar.selectbox("Select the location you want to view"
                            , list(locations.keys()))
latitude, longitude, code = locations[countries]["latitude"], locations[countries]["longitude"], locations[countries]["code"]

coll1, coll2, coll3 = st.columns(3)
with coll2:
  st.image(f"https://flagsapi.com/{code}/flat/64.png")

Current_Weather_Details = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,rain,is_day,showers,snowfall,weather_code,cloud_cover,pressure_msl,surface_pressure,wind_speed_10m,wind_direction_10m,wind_gusts_10m")
current_response = Current_Weather_Details.json()
temperature=current_response['current']['temperature_2m']
humidity=current_response['current']['relative_humidity_2m'] 
apparent_temperature=current_response['current']['apparent_temperature']
precipitation=current_response['current']['precipitation']
rain=current_response['current']['rain']
is_day=current_response['current']['is_day']
showers=current_response['current']['showers']
snowfall=current_response['current']['snowfall']   
cloud_cover=current_response['current']['cloud_cover']
pressure_msl=current_response['current']['pressure_msl']
surface_pressure=current_response['current']['surface_pressure']    
wind_speed_10m=current_response['current']['wind_speed_10m']
wind_direction_10m=current_response['current']['wind_direction_10m']
wind_gusts_10m=current_response['current']['wind_gusts_10m']   

Weather_Forecast_Details = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=temperature_2m_max,temperature_2m_min,apparent_temperature_max,apparent_temperature_min,daylight_duration,sunshine_duration,precipitation_sum,rain_sum,showers_sum,snowfall_sum,precipitation_hours,precipitation_probability_max,wind_speed_10m_max,wind_gusts_10m_max,wind_direction_10m_dominant&timezone=auto")
forecast_response = Weather_Forecast_Details.json()
data = df = pd.DataFrame({
    'Date': forecast_response['daily']['time'],
    'Temperature Max (°C)': forecast_response['daily']['temperature_2m_max'],
    'Temperature Min (°C)': forecast_response['daily']['temperature_2m_min'],
    'Apparent Temperature Max (°C)': forecast_response['daily']['apparent_temperature_max'],
    'Apparent Temperature Min (°C)': forecast_response['daily']['apparent_temperature_min'],
    'Daylight Duration (hours)': forecast_response['daily']['daylight_duration'],
    'Sunshine Duration (hours)': forecast_response['daily']['sunshine_duration'],
    'Rain Sum (mm)': forecast_response['daily']['rain_sum'],
    'Showers Sum (mm)': forecast_response['daily']['showers_sum'],
    'Snowfall Sum (mm)': forecast_response['daily']['snowfall_sum'],
    'Precipitation Sum (mm)': forecast_response['daily']['precipitation_sum'],
    'Precipitation Hours': forecast_response['daily']['precipitation_hours'],
    'Precipitation Probability Max (%)': forecast_response['daily']['precipitation_probability_max'],
    'Wind Speed 10m Max (m/s)': forecast_response['daily']['wind_speed_10m_max'],
    'Wind Gusts 10m Max (m/s)': forecast_response['daily']['wind_gusts_10m_max'],
    'Wind Direction 10m Dominant (°)': forecast_response['daily']['wind_direction_10m_dominant']
})


with st.sidebar:
    st.header("Current Weather Configuration")
    Current_Weather = st.selectbox("Select the weather parameter you want to view"
                     , ["Temperature", "Humidity", "Apparent Temperature", "Precipitation", "Rain", "Is Day", "Showers", "Snowfall", "Cloud cover", "Pressure MSL", "Surface Pressure", "Wind Speed 10m", "Wind Direction 10m", "Wind Gusts 10m"])
    st.header("Weather Forecast Configuration")
    Forecast_Weather = st.selectbox("Select the weather parameter you want to view"
                        , ["Temperature Max", "Temperature Min", "Apparent Temperature Max", "Apparent Temperature Min", "Daylight Duration", "Sunshine Duration", "Rain Sum", "Showers Sum", "Snowfall Sum", "Precipitation Sum", "Precipitation Hours", "Precipitation Probability Max", "Wind Speed 10m Max", "Wind Gusts 10m Max", "Wind Direction 10m Dominant"])

col1, col2 = st.columns(2)
with col1:
    st.header("Current Weather")
    if Current_Weather   == "Temperature":
        st.write(f"The current temperature is {temperature}°C")
    if Current_Weather == "Humidity":
        st.write(f"The current humidity is {humidity}%")
    if Current_Weather == "Apparent Temperature":
        st.write(f"The current apparent temperature is {apparent_temperature}°C")
    if Current_Weather == "Precipitation":
        st.write(f"The current precipitation is {precipitation}mm")
    if Current_Weather == "Rain":
        st.write(f"The current rain is {rain}mm")
    if Current_Weather == "Is Day":
        st.write(f"It is currently {'daytime' if is_day else 'nighttime'}")
    if Current_Weather == "Showers":
        st.write(f"The current showers is {showers}mm")
    if Current_Weather == "Snowfall":
        st.write(f"The current snowfall is {snowfall}mm")
    if Current_Weather == "Cloud cover":
        st.write(f"The current cloud cover is {cloud_cover}%")
    if Current_Weather == "Pressure MSL":
        st.write(f"The current pressure MSL is {pressure_msl}hPa")
    if Current_Weather == "Surface Pressure":
        st.write(f"The current surface pressure is {surface_pressure}hPa")
    if Current_Weather == "Wind Speed 10m":
        st.write(f"The current wind speed at 10m is {wind_speed_10m}m/s")
    if Current_Weather == "Wind Direction 10m":
        st.write(f"The current wind direction at 10m is {wind_direction_10m}°")
    if Current_Weather == "Wind Gusts 10m":
        st.write(f"The current wind gusts at 10m is {wind_gusts_10m}m/s")

with col2:
    st.header("Weather Forecast")
    if Forecast_Weather == "Temperature Max":
        st.line_chart(data, x='Date', y='Temperature Max (°C)')
    if Forecast_Weather == "Temperature Min":
        st.line_chart(data, x='Date', y='Temperature Min (°C)')
    if Forecast_Weather == "Apparent Temperature Max":
        st.line_chart(data, x='Date', y='Apparent Temperature Max (°C)')
    if Forecast_Weather == "Apparent Temperature Min":
        st.line_chart(data, x='Date', y='Apparent Temperature Min (°C)')
    if Forecast_Weather == "Daylight Duration":
        st.line_chart(data, x='Date', y='Daylight Duration (hours)')
    if Forecast_Weather == "Sunshine Duration":
        st.line_chart(data, x='Date', y='Sunshine Duration (hours)')
    if Forecast_Weather == "Rain Sum":
        st.line_chart(data, x='Date', y='Rain Sum (mm)')
    if Forecast_Weather == "Showers Sum":
        st.line_chart(data, x='Date', y='Showers Sum (mm)')
    if Forecast_Weather == "Snowfall Sum":
        st.line_chart(data, x='Date', y='Snowfall Sum (mm)')
    if Forecast_Weather == "Precipitation Sum":
        st.line_chart(data, x='Date', y='Precipitation Sum (mm)')
    if Forecast_Weather == "Precipitation Hours":
        st.line_chart(data, x='Date', y='Precipitation Hours')
    if Forecast_Weather == "Precipitation Probability Max":
        st.line_chart(data, x='Date', y='Precipitation Probability Max (%)')
    if Forecast_Weather == "Wind Speed 10m Max":
        st.line_chart(data, x='Date', y='Wind Speed 10m Max (m/s)')
    if Forecast_Weather == "Wind Gusts 10m Max":
        st.line_chart(data, x='Date', y='Wind Gusts 10m Max (m/s)')
    if Forecast_Weather == "Wind Direction 10m Dominant":
        st.line_chart(data, x='Date', y='Wind Direction 10m Dominant (°)')



