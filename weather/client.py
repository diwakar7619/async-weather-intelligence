import random
import asyncio


async def fetch_weather(city):
    await asyncio.sleep(random.uniform(1, 3))
    weather = random.choice(["sunny", "cloudy", "rainy", "stormy"])
    return {"city": city, "weather": weather}
