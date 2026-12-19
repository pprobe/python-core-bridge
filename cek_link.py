import asyncio
import httpx

async def main():
    try:
        with open("urls.txt", "r", encoding="utf-8") as f:
            async with httpx.AsyncClient() as client:
                for line in f:
                    url = line.strip()
                    if not url:
                        continue
                    try:
                        response = await client.get(url)
                        print(url, response.status_code)
                    except httpx.RequestError:
                        print(f"gagal konek: {url}")
    except FileNotFoundError:
        print("file tidak ada")

asyncio.run(main())
