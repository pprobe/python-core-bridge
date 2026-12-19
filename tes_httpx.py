import asyncio
import httpx

async def cek_api():
    url = "https://httpbin.org/get"
    async with httpx.AsyncClient() as client:
    	response = await client.get(url)
    	print(response.status_code)

asyncio.run(cek_api())
