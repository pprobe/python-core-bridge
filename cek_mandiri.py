import logging
import os
import httpx
from dotenv import load_dotenv
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

def main():
	load_dotenv()
	timeout = os.getenv("TIMEOUT")
	try: 
		timeout_val = float(timeout) 
	
	except (TypeError, ValueError):
		timeout_val = 5.0
	try:
		with open("urls.txt", "r", encoding="utf-8") as f:
			with httpx.Client() as client:
				for line in f:
					x = line.strip()
					if not x:
						continue
					try:
						res = client.get(x, timeout=timeout_val)

					except httpx.RequestError:
						logger.warning("gagal: %s", x)
	except FileNotFoundError:
		logger.warning("file gak ada")

if __name__ == "__main__":
    main()
