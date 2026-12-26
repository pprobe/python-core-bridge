from active import baca_urls


def test_baca_urls_normal(tmp_path):
    file_tes = tmp_path / "urls.txt"
    file_tes.write_text("  https://a.test  \n\nhttps://b.test\n", encoding="utf-8")

    hasil = baca_urls(file_tes)

    assert hasil == ["https://a.test", "https://b.test"]


def test_baca_urls_file_tidak_ada(tmp_path):
    file_hilang = tmp_path / "tidak_ada.txt"

    hasil = baca_urls(file_hilang)

    assert hasil == []