import time
import asyncio
from weather.orchestrator import fetch_all_weather


async def main():
    cities = ["Bikaner", "Jaipur", "Jodhpur", "Udaipur"]
    start_time = time.time()
    results = await fetch_all_weather(cities)
    end_time = time.time()
    execution_time = end_time - start_time
    print(f"Execution Time: {execution_time:.2f} seconds")
    for result in results:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
