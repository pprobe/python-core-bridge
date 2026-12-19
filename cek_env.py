import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")
if api_key is None:
	print("api key tidak valid atau belum ada")
else:
	print(f"api key {api_key}")
