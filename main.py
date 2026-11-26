import tkinter as tk
from tkinter import messagebox
import requests
from config import API_KEY


BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def get_weather():

    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return

    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"].title()
        wind_speed = data["wind"]["speed"]

        weather_label.config(
            text=f"Weather in {data['name']}, {data['sys']['country']}"
        )

        temp_label.config(text=f"{temperature} °C")
        condition_label.config(text=description)
        humidity_label.config(text=f"Humidity: {humidity}%")
        feels_label.config(text=f"Feels Like: {feels_like} °C")
        wind_label.config(text=f"Wind Speed: {wind_speed} m/s")

        get_forecast(city)

    except requests.exceptions.HTTPError:
        messagebox.showerror(
            "Error",
            "City not found or API key is not active yet."
        )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "Network Error",
            "Please check your internet connection."
        )

    except (KeyError, ValueError):
        messagebox.showerror(
            "Error",
            "Unable to read weather information."
        )


def get_forecast(city):

    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(
            FORECAST_URL,
            params=params,
            timeout=10
        )
        response.raise_for_status()

        data = response.json()

        forecast_text = ""

        for item in data["list"]:
            if "12:00:00" in item["dt_txt"]:
                date = item["dt_txt"].split()[0]
                temp = item["main"]["temp"]
                condition = item["weather"][0]["description"].title()

                forecast_text += (
                    f"{date} | {temp} °C | {condition}\n"
                )

        forecast_label.config(text=forecast_text)

    except (requests.exceptions.RequestException, KeyError):
        forecast_label.config(
            text="Forecast information unavailable."
        )


# Main Window
root = tk.Tk()
root.title("Weather App")
root.geometry("500x650")
root.configure(bg="#DCEBFA")
root.resizable(False, False)


# Heading
title = tk.Label(
    root,
    text="WEATHER APP",
    font=("Arial", 25, "bold"),
    bg="#DCEBFA",
    fg="#123B65"
)
title.pack(pady=20)


# City Input
city_entry = tk.Entry(
    root,
    font=("Arial", 15),
    justify="center",
    width=25
)
city_entry.pack(pady=10)

city_entry.insert(0, "Enter City Name")


# Search Button
search_button = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 13, "bold"),
    bg="#1769AA",
    fg="white",
    command=get_weather
)
search_button.pack(pady=10)


# Weather Information
weather_label = tk.Label(
    root,
    text="Search for a city",
    font=("Arial", 18, "bold"),
    bg="#DCEBFA",
    fg="#123B65"
)
weather_label.pack(pady=15)


temp_label = tk.Label(
    root,
    text="-- °C",
    font=("Arial", 32, "bold"),
    bg="#DCEBFA",
    fg="#1769AA"
)
temp_label.pack(pady=5)


condition_label = tk.Label(
    root,
    text="Weather Condition",
    font=("Arial", 16),
    bg="#DCEBFA"
)
condition_label.pack(pady=5)


humidity_label = tk.Label(
    root,
    text="Humidity: --",
    font=("Arial", 13),
    bg="#DCEBFA"
)
humidity_label.pack(pady=5)


feels_label = tk.Label(
    root,
    text="Feels Like: --",
    font=("Arial", 13),
    bg="#DCEBFA"
)
feels_label.pack(pady=5)


wind_label = tk.Label(
    root,
    text="Wind Speed: --",
    font=("Arial", 13),
    bg="#DCEBFA"
)
wind_label.pack(pady=5)


# Forecast Section
forecast_heading = tk.Label(
    root,
    text="5 DAY WEATHER FORECAST",
    font=("Arial", 16, "bold"),
    bg="#DCEBFA",
    fg="#123B65"
)
forecast_heading.pack(pady=20)


forecast_label = tk.Label(
    root,
    text="Forecast will appear here",
    font=("Arial", 11),
    bg="#DCEBFA",
    justify="center"
)
forecast_label.pack(pady=5)


root.mainloop()