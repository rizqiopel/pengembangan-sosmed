import argparse
import base64
import json
import ssl
import urllib.error
import urllib.request
from pathlib import Path
import certifi

ROOT = Path(__file__).resolve().parents[2]
ENV_PATH = ROOT / ".env"

IG_ID = "69c2bd275f0c5e58b4988bce"
RAW_BASE = "https://raw.githubusercontent.com/rizqiopel/pengembangan-sosmed/main/konten/batch_31_des_2_jan"

REELS = [
    {
        "folder": "reels_b2_ig3_rekap_2027",
        "title": "Demo Sistem Rekap 2027: Auto-Timestamp & 1-Klik PDF",
        "scheduleAt": "2026-12-31T19:30:00+07:00",
        "desc": """Ini alasan kenapa banyak yang ketagihan pakai pola 1 Tab Master + Google Apps Script buat kerja tahunan.

Di file Sistem Rekap 2027 ini:
✅ Cukup 1 tab `Data_Master_2027` buat input setahun penuh
✅ Ubah status jadi "Selesai" → tanggal & jam selesai otomatis tercatat
✅ Dropdown bulan di `Tab_Ringkasan` otomatis update angka & grafik
✅ 1 klik menu `⚡ Rekap 2027` → laporan PDF langsung tersimpan di Google Drive

Save videonya biar gampang dicari, dan komen "MAU" kalau mau paket gratis lengkapnya (.xlsx + kode Apps Script + PDF 10 Prompt AI) untuk modal masuk kerja Senin 4 Januari! 👇

#GoogleSheetsIndonesia #GoogleAppsScript #SistemRekap2027 #TipsAdmin #OtomasiKerja""",
    },
    {
        "folder": "reels_b2_ig4_ai_ke_tabel",
        "title": "Stop Copy-Paste Hasil AI ke Google Sheets Satu Baris Satu Baris",
        "scheduleAt": "2027-01-01T19:00:00+07:00",
        "desc": """Sering kesel gara-gara hasil AI udah bagus, tapi pas dipindah ke Google Sheets atau Excel malah berantakan numpuk di satu kolom?

Coba trik 1 kalimat ini + fitur Export to Sheets di Gemini. Sekali tempel, langsung rapi jadi tabel siap olah!

Save video ini buat dipakai Senin besok, dan bagikan ke rekan kerja atau guru yang sering bikin tabel dari AI! 👍

#TipsGemini #GoogleSheets #BelajarAI #TipsAdmin #AIPraktis""",
    },
    {
        "folder": "reels_b2_ig7_siap_senin_15m",
        "title": "Stop Mulai Senin 4 Januari dengan 10 Tab Berantakan (Alur 15 Menit)",
        "scheduleAt": "2027-01-02T19:00:00+07:00",
        "desc": """Besok Minggu biar bisa istirahat tanpa mikirin kerjaan numpuk, coba jalankan alur 15 menit ini:

⏱️ Menit 1–5: Bedah PDF proker/silabus pakai NotebookLM
⏱️ Menit 6–10: Pindahkan daftar tugas & deadline ke 1 Tab Master Google Sheets
⏱️ Menit 11–15: Kunci 1 template prompt P-T-F buat kerjaan mingguan

Simple, gratis, dan langsung bikin Senin 4 Januari terasa jauh lebih ringan. Save videonya & kirim ke teman yang lagi siap-siap masuk kerja atau semester genap! 👇

#NotebookLM #GoogleSheets #PersiapanKerja #TipsGuru #AIPraktis""",
    },
]


def load_env(path: Path) -> dict:
    env = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--resolution", default="1080p")
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()

    if not args.execute:
        for r in REELS:
            mp4_name = f"{r['folder']}-{args.resolution}.mp4"
            url = f"{RAW_BASE}/{r['folder']}/out/{mp4_name}"
            print(f"[DRY-RUN] {r['title']} -> {r['scheduleAt']} | {url}")
        return

    env = load_env(ENV_PATH)
    pair = f"{env['REPLIZ_ACCESS_KEY']}:{env['REPLIZ_SECRET_KEY']}"
    auth = base64.b64encode(pair.encode("utf-8")).decode("ascii")
    ssl_ctx = ssl.create_default_context(cafile=certifi.where())

    for r in REELS:
        mp4_name = f"{r['folder']}-{args.resolution}.mp4"
        local_mp4 = Path(__file__).resolve().parent / r["folder"] / "out" / mp4_name
        if not local_mp4.exists():
            raise FileNotFoundError(
                f"File MP4 belum ditemukan di {local_mp4}. Ekspor dulu dari Motlab Viewer!"
            )
        url = f"{RAW_BASE}/{r['folder']}/out/{mp4_name}"
        payload = {
            "title": r["title"],
            "description": r["desc"],
            "type": "video",
            "medias": [
                {
                    "alt": "",
                    "customThumbnail": False,
                    "type": "video",
                    "thumbnail": "",
                    "url": url,
                }
            ],
            "accountId": IG_ID,
            "scheduleAt": r["scheduleAt"],
        }
        data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            "https://api.repliz.com/public/schedule",
            data=data_bytes,
            method="POST",
            headers={
                "Authorization": f"Basic {auth}",
                "Accept": "application/json",
                "Content-Type": "application/json; charset=utf-8",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=25, context=ssl_ctx) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                print(f"[OK] {r['title']} -> id={data.get('_id')} status={data.get('status')}")
        except urllib.error.HTTPError as err:
            detail = err.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Gagal POST {r['title']}: HTTP {err.code} - {detail}") from err


if __name__ == "__main__":
    main()
