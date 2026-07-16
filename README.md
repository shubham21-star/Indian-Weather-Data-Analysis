# Indian Weather Data Analysis

A Python-based data analysis project that fetches real-time weather data for Indian state capitals using the OpenWeatherMap API. The collected data is analyzed with Pandas and visualized using Matplotlib and Seaborn.

---

## Preview

> Add screenshots of your generated graphs here after running the project.

| Temperature | Humidity |
|-------------|----------|
| ![](images/temperature.png) | ![](images/humidity.png) |

| Wind Speed | Correlation Heatmap |
|------------|---------------------|
| ![](images/wind_speed.png) | ![](images/heatmap.png) |

---

## Features

- Fetches live weather data using the OpenWeatherMap API
- Covers Indian state capitals
- Stores weather information in CSV format
- Performs basic statistical analysis
- Generates multiple visualizations
- Organizes outputs into dedicated folders

---

## Technologies Used

| Category | Technology |
|----------|------------|
| Language | Python |
| API | OpenWeatherMap API |
| Data Analysis | Pandas |
| Visualization | Matplotlib, Seaborn |
| Data Format | CSV |

---

## Project Structure

```
Indian-Weather-Data-Analysis/
│
├── data/
│   └── india_weather_data.csv
│
├── images/
│   ├── temperature.png
│   ├── humidity.png
│   ├── wind_speed.png
│   ├── temp_vs_feels_like.png
│   └── heatmap.png
│
├── weather_analysis.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```bash