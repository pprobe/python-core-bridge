# python-core-bridge

Repo latihan fondasi backend Python yang mencakup file I/O, error handling, structured logging, konfigurasi environment (`.env`), serta HTTP client sinkron dan asinkron (`httpx` + `asyncio`).

## Struktur File
- `active.py` — URL checker asinkron menggunakan `httpx.AsyncClient` dan `asyncio.gather()`. Membaca daftar URL dari `urls.txt`, mencatat latency (`latency_ms`) serta status/error, dan menyimpan hasil ke `hasil.json`.
- `cek_mandiri.py` — URL checker sinkron menggunakan `httpx.Client` dengan konfigurasi `TIMEOUT` dari `.env` (fallback `5.0` detik) dan logging status per-URL ke terminal.
- `cek_link.py`, `tes_httpx.py`, `tes_async.py` — latihan awal async dan HTTP request.
- `cek_env.py`, `tryexcept.py`, `baca_angka.py` — latihan dasar environment variable, error handling, file I/O, dan logging.

## Setup Environment
1. Aktifkan virtual environment:
   ```bash
   source .venv/bin/activate