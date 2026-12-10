"""Week 14 student starter: Live Data (Weather) Explainer.

Complete the six _____ blanks with your teacher BEFORE running the full app.
We use two services: Open-Meteo for facts and Gemini for explanation.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import requests
import streamlit as st
from common import get_client, get_model

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

# CHECKPOINT 1: What does timeout prevent?
# BLANK 1: Wait at most 10 seconds for the weather service.
TIMEOUT_SECONDS = 10


def get_weather(latitude, longitude):
    """Fetch current weather measurements from Open-Meteo."""
    response = requests.get(
        WEATHER_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m",
        },
        timeout=TIMEOUT_SECONDS,
    )
    response.raise_for_status()  # Raises an error for non-success HTTP statuses.
    data = response.json()
    current = data["current"]

    # CHECKPOINT 2: The API returned a dictionary. Which keys hold our facts?
    # BLANK 2: The API field for temperature at 2 meters.
    # BLANK 3: The API field for wind speed at 10 meters.
    return {
        "temperature_c": current["temperature_2m"],
        "wind_kmh": current["wind_speed_10m"],
    }


def explain_weather(facts, activity):
    """Ask Gemini to interpret, NOT replace, the weather measurements."""
    client = get_client()
    # CHECKPOINT 4: Facts come from the weather API. Interpretation comes from Gemini.
    # BLANK 6: Which variable describes what the student wants to do outside?
    prompt = f"""
You explain weather measurements to a high-school student planning a {activity}.
Use ONLY the following facts: {facts}.
Explain the temperature and wind in 2-3 short sentences.
Do not invent weather conditions, rain, alerts, forecasts, or safety guarantees.
Say that these two measurements alone cannot establish whether an activity is safe.
"""
    response = client.models.generate_content(model=get_model(), contents=prompt)
    if not response.text:
        raise ValueError("Gemini returned an empty explanation.")
    return response.text


st.title("🌤️ Live Weather Activity Explainer")
st.caption("Week 14 | Measured facts vs. AI explanation")
st.info("Weather measurements come from Open-Meteo. Gemini only explains those facts; it does not verify outdoor safety.")

# Supplied coordinates; these are NOT current weather readings.
place = st.selectbox("Example location", ["Cleveland, Ohio", "San Francisco, California"])
coordinates = {
    "Cleveland, Ohio": (41.4993, -81.6944),
    "San Francisco, California": (37.7749, -122.4194),
}
lat, lon = coordinates[place]
latitude = st.number_input("Latitude", min_value=-90.0, max_value=90.0, value=float(lat), format="%.4f")
longitude = st.number_input("Longitude", min_value=-180.0, max_value=180.0, value=float(lon), format="%.4f")
activity = st.text_input("Activity", value="school walk", max_chars=80).strip()

# These two switches let the teacher demonstrate behavior without relying on live services.
use_sample = st.checkbox("Use example weather data (no network)")
simulate_failure = st.checkbox("Simulate weather API timeout")

if st.button("Explain weather"):
    try:
        if simulate_failure:
            raise requests.Timeout("Teaching demonstration: timeout")
        if use_sample:
            facts = {"temperature_c": 12.0, "wind_kmh": 18.0}
            source_label = "Teacher-provided SAMPLE data, not current weather"
        else:
            facts = get_weather(latitude, longitude)
            source_label = "Open-Meteo live weather API"
    except (requests.RequestException, KeyError, ValueError, TypeError):
        st.error("Weather data is unavailable. Please try again or use example data.")
        st.stop()

    st.subheader("1. Raw weather facts")
    # BLANK 4: Which Streamlit method displays dictionaries as JSON?
    st.json(facts)
    # BLANK 5: Name the source of the live weather measurements.
    if use_sample:
        st.caption(f"Data source: {source_label}")
    else:
        st.caption("Data source: Open-Meteo")

    st.subheader("2. Gemini explanation")
    if not activity:
        st.warning("Enter an activity first.")
        st.stop()
    try:
        with st.spinner("Asking Gemini to explain the measurements..."):
            explanation = explain_weather(facts, activity)
        st.write(explanation)
    except Exception:
        st.error("Gemini explanation unavailable. The raw facts above are still shown.")

# CHECKPOINT 5: TEST
# 1. Test two different locations with live data.
# 2. Check that raw facts remain visible even if Gemini fails.
# 3. Check the simulated timeout shows a friendly error.
# 4. Try the SAMPLE switch and explain why its numbers are NOT live facts.
# 5. Can Gemini promise it is safe to go outside? Why not?
