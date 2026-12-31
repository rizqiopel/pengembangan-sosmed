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

IG2_ALTS = [
    "Cover Stop Bawa Kebiasaan File Berantakan 2026 ke Tahun Baru 5 Reset Kerja 20 Menit",
    "Reset 1 Arsipkan semua file 2026 ke satu folder ARSIP_2026",
    "Reset 2 Kunci pola nama file YYYY-MM_Kategori_NamaFile",
    "Reset 3 Ganti 12 file bulanan menjadi 1 Tab Master",
    "Reset 4 dan 5 Simpan 5 prompt andalan dan pasang 1 otomasi kecil di Sheets",
    "Checklist 5 reset kerja 20 menit siap 2027",
]

IG6_ALTS = [
    "Cover Jangan Print-Save Manual Lagi Tombol 1-Klik Ekspor PDF di Google Sheets",
    "Masalah lama atur margin PDF manual dan tabel terpotong",
    "Solusi menu custom Apps Script A4 Landscape simpan otomatis ke Google Drive",
    "Prompt siap copas ke Gemini atau ChatGPT untuk membuat kode Ekspor PDF",
    "Langkah pasang 3 menit di editor Code.gs Apps Script",
    "CTA paket gratis Sistem Rekap 2027 komen MAU",
]

FEEDS = [
    {
        "label": "B2-IG1 Single Card - Kam 31 Des 13:30 WIB",
        "body": {
            "title": "4 Kata Kunci Output AI Langsung Rapi Masuk Tabel Google Sheets",
            "description": """Masalah yang paling sering kejadian pas pakai AI buat kerja admin: jawabannya bagus, tapi pas di-copy ke Google Sheets malah numpuk semua di kolom A.

Padahal cukup tambahin 1 kalimat instruksi format di akhir prompt — hasilnya langsung rapi jadi kolom dan baris terpisah.

Simpan contekan 1 layar ini buat pegangan kerja di 2027, dan tag teman yang masih suka rapihin tabel AI secara manual satu per satu! 👇

#GoogleSheets #TipsGemini #PromptAI #TipsAdmin #KerjaCerdas""",
            "type": "image",
            "medias": [
                {
                    "type": "image",
                    "url": f"{RAW_BASE}/b2_ig1_ai_ke_tabel/b2_ig1_slide_01.png",
                    "thumbnail": "",
                    "customThumbnail": False,
                    "alt": "Cheat Sheet 4 Kata Kunci Biar Hasil AI Langsung Rapi Masuk Tabel",
                }
            ],
            "accountId": IG_ID,
            "scheduleAt": "2026-12-31T13:30:00+07:00",
        },
    },
    {
        "label": "B2-IG2 Carousel 6-Slide - Kam 31 Des 16:30 WIB",
        "body": {
            "title": "5 Reset Kerja 20 Menit Sebelum Masuk Tahun Baru 2027",
            "description": """Sebelum nutup laptop di penghujung 2026, coba luangkan 20 menit buat 5 reset sederhana ini.

Nggak perlu beli aplikasi mahal atau ganti laptop baru — cukup beresin cara simpan file, pola 1 tab master, dan simpan 5 prompt andalan biar awal Januari nanti langsung jalan enteng.

Save biar nggak lupa pas beberes laptop, dan komen mana kebiasaan 2026 yang paling pengen kamu tinggalin! 👇

#Persiapan2027 #Produktivitas #TipsKerja #GoogleSheets #OtomasiKerja""",
            "type": "album",
            "medias": [
                {
                    "type": "image",
                    "url": f"{RAW_BASE}/b2_ig2_reset_kerja_2027/b2_ig2_slide_{i:02d}.png",
                    "thumbnail": "",
                    "customThumbnail": False,
                    "alt": alt,
                }
                for i, alt in enumerate(IG2_ALTS, start=1)
            ],
            "accountId": IG_ID,
            "scheduleAt": "2026-12-31T16:30:00+07:00",
        },
    },
    {
        "label": "B2-IG5 Single Card - Sab 2 Jan 08:00 WIB",
        "body": {
            "title": "5 Rumus Google Sheets Penyelamat 80% Kerjaan Rekap 2027",
            "description": """Kamu nggak perlu hafal ratusan rumus spreadsheet buat bikin laporan kerja yang rapi dan otomatis.

Dari pengalaman merapikan rekap admin & sekolah, 5 rumus ini saja sudah cukup buat menyelesaikan sekitar 80% kebutuhan harian — apalagi kalau digabung sama Gemini buat bantu nuliskan formulanya.

Save contekan 1 layar ini buat bekal masuk kerja Senin 4 Januari nanti! Rumus mana yang paling sering kamu pakai? Tulis di bawah 👇

#GoogleSheets #RumusExcel #TipsAdmin #TipsKerja #Produktivitas""",
            "type": "image",
            "medias": [
                {
                    "type": "image",
                    "url": f"{RAW_BASE}/b2_ig5_5_rumus_sheets/b2_ig5_slide_01.png",
                    "thumbnail": "",
                    "customThumbnail": False,
                    "alt": "Cheat Sheet 5 Rumus Google Sheets Penyelamat 80% Kerjaan Rekap 2027",
                }
            ],
            "accountId": IG_ID,
            "scheduleAt": "2027-01-02T08:00:00+07:00",
        },
    },
    {
        "label": "B2-IG6 Carousel 6-Slide - Sab 2 Jan 13:30 WIB",
        "body": {
            "title": "Cara Bikin Tombol 1-Klik Ekspor PDF di Google Sheets Pakai AI",
            "description": """Tiap tutup bulan masih bolak-balik atur margin Print → Save as PDF biar tabel nggak kepotong?

Dengan Google Apps Script (yang kodenya cukup diminta ke AI), kamu bisa pasang tombol custom 1-klik langsung di menu atas Google Sheets — otomatis ekspor A4 landscape rapi ke Google Drive lengkap sama link file-nya.

Save dulu buat panduan praktik hari Senin, atau komen "MAU" kalau mau versi jadinya langsung dari paket gratis Sistem Rekap 2027! 👇

#GoogleAppsScript #GoogleSheets #OtomasiKerja #TipsAdmin #BelajarAI""",
            "type": "album",
            "medias": [
                {
                    "type": "image",
                    "url": f"{RAW_BASE}/b2_ig6_ekspor_pdf_apps_script/b2_ig6_slide_{i:02d}.png",
                    "thumbnail": "",
                    "customThumbnail": False,
                    "alt": alt,
                }
                for i, alt in enumerate(IG6_ALTS, start=1)
            ],
            "accountId": IG_ID,
            "scheduleAt": "2027-01-02T13:30:00+07:00",
        },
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
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()

    if not args.execute:
        for f in FEEDS:
            print(f"[DRY-RUN] {f['label']} ({f['body']['type']}, {len(f['body']['medias'])} media) -> {f['body']['scheduleAt']}")
        return

    env = load_env(ENV_PATH)
    pair = f"{env['REPLIZ_ACCESS_KEY']}:{env['REPLIZ_SECRET_KEY']}"
    auth = base64.b64encode(pair.encode("utf-8")).decode("ascii")
    ssl_ctx = ssl.create_default_context(cafile=certifi.where())

    for f in FEEDS:
        payload = json.dumps(f["body"], ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            "https://api.repliz.com/public/schedule",
            data=payload,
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
                print(f"[OK] {f['label']} -> id={data.get('_id')} status={data.get('status')}")
        except urllib.error.HTTPError as err:
            detail = err.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Gagal POST {f['label']}: HTTP {err.code} - {detail}") from err


if __name__ == "__main__":
    main()
