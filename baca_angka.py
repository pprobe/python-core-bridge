import logging

logging.basicConfig(
	level=logging.INFO,
	format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)

def main():
	nama_file = "angka.txt"
	total = 0

	try:
		with open(nama_file, "r", encoding="utf-8") as f:
			for line in f:
				teks = line.strip()
				try:
					angka=int(teks)
					total = total+angka
				except ValueError:
					logger.warning(f"baris gagal: {teks}")

			logger.info(f"total = {total}")
	except FileNotFoundError:
		logger.error(f"file {nama_file} nggak ketemu")

if __name__ == "__main__":
	main()
