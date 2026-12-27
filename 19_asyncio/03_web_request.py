import asyncio
import aiohttp

async def fetch_data(session, url):
    async with session.get(url) as res:
        print(f"Data fetched status = {res.status}")

async def main():
    urls = ["https://httpbin.org/delay/2"] * 3
    async with aiohttp.ClientSession() as session:
        coroutines = [fetch_data(session, url) for url in urls]
        await asyncio.gather(*coroutines)
        
if __name__ == "__main__":
    asyncio.run(main())
