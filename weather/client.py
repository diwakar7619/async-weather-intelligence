import random
import time


def fetch_weather(city):
    time.sleep(random.uniform(1, 3))
    weather = random.choice(["sunny", "cloudy", "rainy", "stormy"])
    return {"city": city, "weather": weather}
