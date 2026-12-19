import logging
logger = logging.getLogger(__name__)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

try:
	x = int("abc")
	logger.info("berhasil: %s", x)
except ValueError:
	logger.exception("gagal ubah ke int")
