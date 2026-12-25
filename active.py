# 1. Import module yang dibutuhkan untuk: async, HTTP client, logging, time, dan json
import asyncio
import httpx
import logging
import time
import json
# 2. Konfigurasi logging dasar (level INFO) dan buat instance logger dengan nama module ini
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
# 3. Buat fungsi sinkron `baca_urls(nama_file)` yang:
#    - membuka file dengan encoding utf-8
#    - mengembalikan list berisi semua URL yang sudah di-strip dan tidak kosong

def baca_urls(nama_file):
    url = []
    try:
        with open(nama_file, "r", encoding="utf-8") as g:
            for line in g:
                urls = line.strip()
                if not urls:
                    continue
                url.append(urls)

    except FileNotFoundError:
        logger.error("file %s tidak ditemukan", nama_file)
        return []
    return url


# 4. Buat fungsi async `cek_satu_url(client, url)` yang:
#    - mencatat waktu mulai (pakai time.perf_counter())
#    - di dalam blok try:
#        - lakukan GET request secara async pakai `client` dengan timeout 5.0
#        - hitung latency dalam milidetik (ms), bulatkan 1 angka desimal
#        - catat log sesuai status_code (INFO untuk 200, WARNING untuk selain 200)
#        - return dict berisi: url, status, latency_ms, error (None)
#    - di dalam blok except (tangkap httpx.RequestError as e):
#        - hitung latency dalam milidetik (ms)
#        - catat log ERROR beserta jenis error-nya
#        - return dict berisi: url, status (None), latency_ms, error (nama class error)
async def cek_satu_url(client,url):
    start = time.perf_counter()
    try:
        resp = await client.get(url, timeout=5.0)
        latency = (time.perf_counter() - start) * 1000
        ms = round(latency, 1)
        if resp.status_code == 200:
            logger.info("%s -> %s (%s ms)", url, resp.status_code, ms)
        else:
            logger.warning("%s -> %s (%s ms)", url, resp.status_code, ms)
        return {
            "url":url,
            "status":resp.status_code,
            "latency_ms":ms,
            "error":None
        }
    except httpx.RequestError as e:
        error = type(e).__name__
        latency = (time.perf_counter() - start) * 1000
        ms = round(latency, 1)
        logger.error("%s -> %s (%s ms)", url, error, ms)
        return {
            "url":url,
            "status":None,
            "latency_ms":ms,
            "error":error
        }
# 5. Buat fungsi async `main()` yang:
#    - memanggil `baca_urls("urls.txt")` dan simpan ke variabel `urls`
#    - catat log INFO jumlah URL yang akan dicek
#    - buka `async with httpx.AsyncClient() as client:`
#        - buat daftar task `cek_satu_url(client, u)` untuk setiap `u` di `urls`
#        - jalankan semua task secara bersamaan dengan `await asyncio.gather(*tasks)`
#    - simpan hasil list dict ke `hasil.json` (encoding utf-8, indent=2)
#    - catat log INFO bahwa proses selesai

# 6. Jalankan `main()` menggunakan `asyncio.run(...)`
async def main():
    urls = baca_urls("urls.txt")
    linfo = len(urls)
    logger.info(linfo)
    async with httpx.AsyncClient() as client:
        tasks = [cek_satu_url(client, u) for u in urls]
        results = await asyncio.gather(*tasks)
    with open ("hasil.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    logger.info("selesai")
asyncio.run(main()) 

    

