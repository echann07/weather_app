import requests
from flask import Flask, render_template, request

app = Flask(__name__)

def get_weather(city):
    """Ask wttr.in for the current weather in `city`. Return a dict, or None on
error."""
    url = "https://wttr.in/" + city.replace(" ", "+") + "?format=j1"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        current = data["current_condition"][0]
        description = current["weatherDesc"][0]["value"]
        temperature = int(current["temp_F"])
        feels_like = int(current["FeelsLikeF"])
        humidity = current["humidity"]
        wind_speed = current["windspeedMiles"]

        emoji = get_weather_emoji(description)
        return {
            "temp": temperature,
            "feels_like": feels_like,
            "description": description,
            "humidity": humidity,
            "wind": wind_speed,
            "emoji": emoji,
        }
    except Exception:
        return None
    

def get_weather_emoji(description):
    """Return a weather emoji that matches the description text."""
    desc = description.lower()
    if "sun" in desc or "clear" in desc:
        return "☀️"
    if "cloud" in desc or "overcast" in desc:
        return "🌤️"
    if "rain" in desc or "drizzle" in desc:
        return "🌧️"
    if "snow" in desc:
        return "❄️"
    if "storm" in desc or "thunder" in desc:
        return "🌩️"
    if "fog" in desc or "mist" in desc:
        return "🌫️"
    return " "


@app.route("/")
def home():
    city = request.args.get("city", "").strip()

    weather = None
    error_message = None

    if city:
        weather = get_weather(city)
        if weather is None:
            error_message = "No results found for '" + city + "'. Try another city."

    return render_template(
        "index.html", 
        city=city,
        weather = weather,
        error = error_message,
    )
    

if __name__ == "__main__":
    app.run(debug = True)