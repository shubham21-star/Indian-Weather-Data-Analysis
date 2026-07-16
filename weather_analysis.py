"""
=========================================================
Indian Weather Data Analysis
Author : Shubham Kumar

Description:
This project fetches real-time weather data of Indian
state capitals using the OpenWeatherMap API, performs
basic data analysis, and creates visualizations.

Libraries Used:
- requests
- pandas
- matplotlib
- seaborn
=========================================================
"""

import os
import time
import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# API Configuration

API_KEY = input("Enter your OpenWeather API Key: ").strip()

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Create folders if they don't exist (with help of AI)
os.makedirs("data", exist_ok=True)
os.makedirs("images", exist_ok=True)


# Indian States and Capitals

states = {
    "Andhra Pradesh": "Amaravati",
    "Arunachal Pradesh": "Itanagar",
    "Assam": "Dispur",
    "Bihar": "Patna",
    "Chhattisgarh": "Raipur",
    "Goa": "Panaji",
    "Gujarat": "Gandhinagar",
    "Haryana": "Chandigarh",
    "Himachal Pradesh": "Shimla",
    "Jharkhand": "Ranchi",
    "Karnataka": "Bengaluru",
    "Kerala": "Thiruvananthapuram",
    "Madhya Pradesh": "Bhopal",
    "Maharashtra": "Mumbai",
    "Manipur": "Imphal",
    "Meghalaya": "Shillong",
    "Mizoram": "Aizawl",
    "Nagaland": "Kohima",
    "Odisha": "Bhubaneswar",
    "Punjab": "Chandigarh",
    "Rajasthan": "Jaipur",
    "Sikkim": "Gangtok",
    "Tamil Nadu": "Chennai",
    "Telangana": "Hyderabad",
    "Tripura": "Agartala",
    "Uttar Pradesh": "Lucknow",
    "Uttarakhand": "Dehradun",
    "West Bengal": "Kolkata"
}

# Fetch Weather Data

def fetch_weather(city):
    """
    Fetch weather information for a city.
    Returns a dictionary if successful,
    otherwise returns None.
    """

    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        weather = {
            "Temperature": data["main"]["temp"],
            "Feels Like": data["main"]["feels_like"],
            "Humidity": data["main"]["humidity"],
            "Pressure": data["main"]["pressure"],
            "Weather": data["weather"][0]["description"].title(),
            "Wind Speed": data["wind"]["speed"],
            "Clouds": data["clouds"]["all"],
            "Visibility": data.get("visibility", "N/A")
        }

        return weather

    except requests.exceptions.RequestException:
        print(f"Could not fetch data for {city}")
        return None

# Collect Data

def collect_weather_data():

    weather_data = []

    print("\nFetching weather data...\n")

    for state, city in states.items():

        print(f"Getting data for {city}...")

        weather = fetch_weather(city)

        if weather:
            weather["State"] = state
            weather["Capital"] = city
            weather_data.append(weather)

        time.sleep(1)

    df = pd.DataFrame(weather_data)

    return df

# Save CSV

def save_data(df):

    file_path = "data/india_weather_data.csv"

    df.to_csv(file_path, index=False)

    print(f"\nWeather data saved to {file_path}")


# Basic Analysis

def analyze_data(df):

    print("\n========== Weather Summary ==========\n")

    print(f"Total States Covered : {len(df)}")

    print(f"\nAverage Temperature : {df['Temperature'].mean():.2f} °C")

    print(f"Average Humidity : {df['Humidity'].mean():.2f}%")

    print(f"Average Wind Speed : {df['Wind Speed'].mean():.2f} m/s")

    hottest = df.loc[df["Temperature"].idxmax()]

    print("\nHottest State")
    print("----------------")

    print(
        f"{hottest['State']} ({hottest['Capital']}) - "
        f"{hottest['Temperature']} °C"
    )

    coldest = df.loc[df["Temperature"].idxmin()]

    print("\nColdest State")
    print("----------------")

    print(
        f"{coldest['State']} ({coldest['Capital']}) - "
        f"{coldest['Temperature']} °C"
    )

    highest_humidity = df.loc[df["Humidity"].idxmax()]

    print("\nHighest Humidity")

    print(
        f"{highest_humidity['State']} "
        f"({highest_humidity['Humidity']}%)"
    )

    highest_wind = df.loc[df["Wind Speed"].idxmax()]

    print("\nHighest Wind Speed")

    print(
        f"{highest_wind['State']} "
        f"({highest_wind['Wind Speed']} m/s)"
    )


# Create Visualizations

def create_visualizations(df):

    print("\nCreating graphs...")

    # Temperature Chart
    temp_df = df.sort_values("Temperature", ascending=False)

    plt.figure(figsize=(14, 6))
    sns.barplot(data=temp_df, x="State", y="Temperature", color="steelblue")
    plt.xticks(rotation=90)
    plt.title("Temperature in Indian State Capitals")
    plt.xlabel("State")
    plt.ylabel("Temperature (°C)")
    plt.tight_layout()
    plt.savefig("images/temperature.png", dpi=300)
    plt.close()

    # Humidity Chart
    humidity_df = df.sort_values("Humidity", ascending=False)

    plt.figure(figsize=(14, 6))
    sns.barplot(data=humidity_df, x="State", y="Humidity", color="skyblue")
    plt.xticks(rotation=90)
    plt.title("Humidity in Indian State Capitals")
    plt.xlabel("State")
    plt.ylabel("Humidity (%)")
    plt.tight_layout()
    plt.savefig("images/humidity.png", dpi=300)
    plt.close()

    # Wind Speed Chart
    wind_df = df.sort_values("Wind Speed", ascending=False)

    plt.figure(figsize=(14, 6))
    sns.barplot(data=wind_df, x="State", y="Wind Speed", color="mediumseagreen")
    plt.xticks(rotation=90)
    plt.title("Wind Speed in Indian State Capitals")
    plt.xlabel("State")
    plt.ylabel("Wind Speed (m/s)")
    plt.tight_layout()
    plt.savefig("images/wind_speed.png", dpi=300)
    plt.close()

    # Temperature vs Feels Like
    compare_df = df.sort_values("Temperature", ascending=False)

    compare_df.plot(
        x="State",
        y=["Temperature", "Feels Like"],
        kind="bar",
        figsize=(14, 6)
    )

    plt.title("Temperature vs Feels Like")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig("images/temp_vs_feels_like.png", dpi=300)
    plt.close()

    # Correlation Heatmap
    plt.figure(figsize=(8, 6))

    numeric_df = df.select_dtypes(include="number")

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        linewidths=0.5
    )

    plt.title("Weather Data Correlation")
    plt.tight_layout()
    plt.savefig("images/heatmap.png", dpi=300)
    plt.close()

    print("Graphs saved successfully in the images folder.")


# Main Function

def main():

    print("=" * 50)
    print("Indian Weather Data Analysis")
    print("=" * 50)

    weather_df = collect_weather_data()

    if weather_df.empty:
        print("No weather data was collected.")
        return

    save_data(weather_df)

    print("\nFirst Five Records\n")
    print(weather_df.head())

    analyze_data(weather_df)

    create_visualizations(weather_df)

    print("\nProject completed successfully.")
    print("\nGenerated Files:")
    print("- data/india_weather_data.csv")
    print("- images/temperature.png")
    print("- images/humidity.png")
    print("- images/wind_speed.png")
    print("- images/temp_vs_feels_like.png")
    print("- images/heatmap.png")

# Program Entry Point

if __name__ == "__main__":
    main()