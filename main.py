from weather.orchestrator import fetch_all_weather


def main():
    cities = ["Bikaner", "Jaipur", "Jodhpur", "Udaipur"]
    results = fetch_all_weather(cities)
    for result in results:
        print(result)


if __name__ == "__main__":
    main()
