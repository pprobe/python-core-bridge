import asyncio
import httpx

async def fetch(client, url):
    r = await client.get(url, timeout=5.0)
    return url, r.status_code

async def main():
    urls = ["https://httpbin.org/get", "https://httpbin.org/status/404"]
    async with httpx.AsyncClient() as client:
        hasil = await asyncio.gather(*(fetch(client, u) for u in urls))
    for url, code in hasil:
        print(url, code)

if __name__ == "__main__":
    asyncio.run(main())
