import asyncio

from weather.client import fetch_weather


async def fetch_all_weather(cities):
    tasks = [fetch_weather(city) for city in cities]
    return await asyncio.gather(*tasks)
