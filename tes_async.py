
import asyncio

async def sapa():
	print("mulai")
	await asyncio.sleep(2)
	print("selesai")
asyncio.run(sapa())
