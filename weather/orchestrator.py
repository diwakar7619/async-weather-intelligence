from weather.client import fetch_weather


def fetch_all_weather(cities):
    results = []
    for city in cities:
        weather_data = fetch_weather(city)
        results.append(weather_data)
    return results
