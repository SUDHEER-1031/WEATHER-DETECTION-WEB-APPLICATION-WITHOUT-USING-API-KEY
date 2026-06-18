from flask import Flask, render_template, request
import requests
from geopy.geocoders import Nominatim

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    weather = None
    error = None

    if request.method == "POST":

        city = request.form["city"]

        try:

            geolocator = Nominatim(user_agent="weather_app")
            location = geolocator.geocode(city)

            if not location:
                error = "City not found"

            else:

                lat = location.latitude
                lon = location.longitude

                url = (
                    f"https://api.open-meteo.com/v1/forecast?"
                    f"latitude={lat}&longitude={lon}"
                    f"&current=temperature_2m,relative_humidity_2m,"
                    f"apparent_temperature,wind_speed_10m"
                )

                response = requests.get(url)
                data = response.json()

                weather = {
                    "city": city.title(),
                    "temperature": data["current"]["temperature_2m"],
                    "humidity": data["current"]["relative_humidity_2m"],
                    "feels_like": data["current"]["apparent_temperature"],
                    "wind": data["current"]["wind_speed_10m"]
                }

        except Exception as e:
            error = str(e)

    return render_template(
        "index.html",
        weather=weather,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)