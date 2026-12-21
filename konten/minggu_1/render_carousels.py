import os
import subprocess
from pathlib import Path

BASE_DIR = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\minggu_1")
HTML_DIR = BASE_DIR / "_html"
IG1_DIR = BASE_DIR / "ig1_gemini_educator"
IG3_DIR = BASE_DIR / "ig3_sheets_automation"

for d in (HTML_DIR, IG1_DIR, IG3_DIR):
    d.mkdir(parents=True, exist_ok=True)

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

IG1_SLIDES = [
    {
        "num": "01 / 06",
        "tag": "AI PRAKTIS & SERTIFIKASI",
        "title": "Sertifikasi Resmi AI dari Google <span class='hl'>(GRATIS!)</span>",
        "body": "Bukan cuma buat guru madrasah — guru umum & siapa saja yang mau belajar AI secara benar bisa ikut.",
        "footer_cta": "Geser untuk alur lengkap →",
        "is_cover": True,
    },
    {
        "num": "02 / 06",
        "tag": "MENJAWAB KOMENTAR",
        "title": "“Guru non-madrasah bisa ikut nggak, mas?”",
        "body": "Jawabannya: <strong>BISA BANGET!</strong><br><br>Program <strong>Gemini Certified Educator</strong> adalah program resmi dari Google for Education yang terbuka untuk pendidik, staf, maupun pembelajar umum.",
        "footer_cta": "Apa saja yang dipelajari? →",
    },
    {
        "num": "03 / 06",
        "tag": "MATERI UTAMA",
        "title": "Yang Dipelajari di Dalamnya",
        "bullets": [
            ("Cara Kerja AI Secara Sederhana", "Paham batas & kemampuan Gemini tanpa istilah teknis ribet."),
            ("Prompt Praktis untuk Kerja & Mengajar", "Susun materi, ringkas dokumen, & hemat waktu administrasi."),
            ("Etika & Keamanan Data", "Tahu mana data yang aman diproses dan mana yang wajib dijaga."),
        ],
        "footer_cta": "Gimana cara daftarnya? →",
    },
    {
        "num": "04 / 06",
        "tag": "ALUR PENDAFTARAN",
        "title": "3 Langkah Simpel Ikut Sertifikasi",
        "bullets": [
            ("1. Siapkan Akun Google", "Bisa pakai akun Gmail pribadi atau akun belajar.id."),
            ("2. Pelajari Modul Resmi Gratis", "Materi online, bisa diakses kapan saja lewat laptop atau HP."),
            ("3. Kerjakan Ujian Online", "Bentuk pilihan ganda berbasis studi kasus nyata — lulus langsung dapat sertifikat!"),
        ],
        "footer_cta": "Kenapa wajib coba? →",
    },
    {
        "num": "05 / 06",
        "tag": "MANFAAT NYATA",
        "title": "Kenapa Worth It Dicoba Sekarang?",
        "bullets": [
            ("100% Gratis & Resmi", "Sertifikat langsung dari Google, bisa dipajang di CV & LinkedIn."),
            ("Upgrade Skill Terstruktur", "Bukan cuma asal coba-coba prompt, tapi paham kerangka kerjanya."),
            ("Langsung Terpakai Harian", "Efeknya langsung kerasa buat meringankan kerjaan minggu ini juga."),
        ],
        "footer_cta": "Mau link pendaftarannya? →",
    },
    {
        "num": "06 / 06",
        "tag": "AMBIL LINK RESMI",
        "title": "Mau Link Daftar & Panduan Belajarnya?",
        "body": "<strong>1. Save</strong> postingan ini biar nggak lupa<br><strong>2. Follow</strong> @elekngganteng<br><strong>3. Komen “GEMINI”</strong> di bawah 👇<br><br>Nanti link resminya langsung saya kirim!",
        "footer_cta": "Komen “GEMINI” sekarang",
        "is_cta": True,
    },
]

IG3_SLIDES = [
    {
        "num": "01 / 06",
        "tag": "OTOMASI KERJA GRATIS",
        "title": "Masih Copy-Paste Data Satu-Satu?",
        "body": "Kenalan sama <span class='hl'>3 Otomasi Gratis</span> di Google Sheets + Apps Script yang bisa hemat 2 jam kerjamu tiap minggu.",
        "footer_cta": "Geser buat lihat caranya →",
        "is_cover": True,
    },
    {
        "num": "02 / 06",
        "tag": "FITUR TERSEMBUNYI",
        "title": "Sudah Ada di Dalam Google Sheets Kamu",
        "body": "Nggak perlu install software berbayar.<br><br>Cukup buka Google Sheets → klik menu <strong>Extensions → Apps Script</strong>. Gratis, jalan di cloud, dan bisa jalan otomatis bahkan saat laptop mati.",
        "footer_cta": "Otomasi #1 →",
    },
    {
        "num": "03 / 06",
        "tag": "OTOMASI #1",
        "title": "Kirim Email Otomatis dari Google Form",
        "body": "Begitu ada orang mengisi form pendaftaran, pesanan, atau pengajuan:<br><br>Apps Script langsung mengirim <strong>email konfirmasi otomatis</strong> berisi nama & rincian mereka. Nggak perlu balas manual satu per satu!",
        "footer_cta": "Otomasi #2 →",
    },
    {
        "num": "04 / 06",
        "tag": "OTOMASI #2",
        "title": "Generate Surat & Sertifikat PDF Sekali Klik",
        "body": "Punya 100 baris data nama & nomor surat di Sheets?<br><br>Hubungkan dengan 1 template Google Docs → Apps Script otomatis membuat <strong>100 file PDF rapi</strong> tersimpan langsung di Google Drive.",
        "footer_cta": "Otomasi #3 →",
    },
    {
        "num": "05 / 06",
        "tag": "OTOMASI #3",
        "title": "Rekap & Pengingat Otomatis Tiap Pagi",
        "body": "Pakai fitur <strong>Time-Driven Trigger</strong>.<br><br>Set jadwal misal tiap hari jam 07.00 pagi → skrip otomatis merapikan data, cek deadline yang mepet, dan kirim ringkasannya ke email atau grup kamu.",
        "footer_cta": "Nggak bisa coding? Tenang →",
    },
    {
        "num": "06 / 06",
        "tag": "TANPA HARUS JAGO CODING",
        "title": "Kodenya Bisa Dibantu AI!",
        "body": "Kamu cukup tahu alur kerjanya, lalu minta Gemini / ChatGPT buatkan skripnya.<br><br><strong>Save</strong> postingan ini & komen <strong>“SHEETS”</strong> kalau mau tutorial langkah demi langkahnya 👇",
        "footer_cta": "Komen “SHEETS” di bawah",
        "is_cta": True,
    },
]


def build_html(slide: dict, theme: str) -> str:
    if theme == "dark_gemini":
        bg = "radial-gradient(circle at 85% 15%, #1d3557 0%, #0d1321 55%, #090d16 100%)"
        fg = "#f8fafc"
        muted = "#cbd5e1"
        accent = "#38bdf8"
        accent_bg = "rgba(56, 189, 248, 0.14)"
        card_bg = "rgba(255, 255, 255, 0.06)"
        card_border = "rgba(255, 255, 255, 0.14)"
        cta_bg = "linear-gradient(135deg, #0284c7, #2563eb)"
        cta_fg = "#ffffff"
    else:
        bg = "radial-gradient(circle at 88% 12%, #dcfce7 0%, #f8fafc 48%, #f1f5f9 100%)"
        fg = "#0f172a"
        muted = "#334155"
        accent = "#059669"
        accent_bg = "rgba(5, 150, 105, 0.12)"
        card_bg = "#ffffff"
        card_border = "rgba(15, 23, 42, 0.10)"
        cta_bg = "linear-gradient(135deg, #059669, #047857)"
        cta_fg = "#ffffff"

    content_html = ""
    if "bullets" in slide:
        items = []
        for head, desc in slide["bullets"]:
            items.append(
                f"""
                <div class="bullet-card">
                  <div class="bullet-head">{head}</div>
                  <div class="bullet-desc">{desc}</div>
                </div>
                """
            )
        content_html = f"<div class='bullets'>{''.join(items)}</div>"
    else:
        body_cls = "body-lg" if slide.get("is_cover") or slide.get("is_cta") else "body"
        content_html = f"<div class='{body_cls}'>{slide['body']}</div>"

    title_size = "74px" if slide.get("is_cover") else "60px"

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1350px;
    overflow: hidden;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background: {bg};
    color: {fg};
  }}
  .canvas {{
    width: 1080px;
    height: 1350px;
    padding: 84px 88px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .topbar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .pill {{
    display: inline-block;
    padding: 12px 24px;
    border-radius: 999px;
    background: {accent_bg};
    color: {accent};
    font-size: 24px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
  }}
  .num {{
    font-size: 26px;
    font-weight: 700;
    color: {muted};
    letter-spacing: 1px;
  }}
  .main {{
    display: flex;
    flex-direction: column;
    gap: 40px;
  }}
  h1 {{
    font-size: {title_size};
    line-height: 1.14;
    font-weight: 800;
    letter-spacing: -1px;
  }}
  .hl {{
    color: {accent};
  }}
  .body {{
    font-size: 38px;
    line-height: 1.48;
    color: {muted};
  }}
  .body-lg {{
    font-size: 42px;
    line-height: 1.45;
    color: {muted};
  }}
  .body strong, .body-lg strong {{
    color: {fg};
  }}
  .bullets {{
    display: flex;
    flex-direction: column;
    gap: 24px;
  }}
  .bullet-card {{
    background: {card_bg};
    border: 2px solid {card_border};
    border-radius: 24px;
    padding: 28px 34px;
  }}
  .bullet-head {{
    font-size: 32px;
    font-weight: 800;
    color: {accent};
    margin-bottom: 10px;
  }}
  .bullet-desc {{
    font-size: 30px;
    line-height: 1.4;
    color: {muted};
  }}
  .footer {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 32px;
    border-top: 2px solid {card_border};
  }}
  .brand {{
    font-size: 28px;
    font-weight: 700;
    color: {fg};
  }}
  .brand span {{
    color: {muted};
    font-weight: 500;
  }}
  .cta-pill {{
    padding: 16px 30px;
    border-radius: 999px;
    background: {cta_bg};
    color: {cta_fg};
    font-size: 26px;
    font-weight: 700;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="topbar">
      <div class="pill">{slide['tag']}</div>
      <div class="num">{slide['num']}</div>
    </div>
    <div class="main">
      <h1>{slide['title']}</h1>
      {content_html}
    </div>
    <div class="footer">
      <div class="brand">@elekngganteng <span>• AI & Otomasi</span></div>
      <div class="cta-pill">{slide['footer_cta']}</div>
    </div>
  </div>
</body>
</html>"""


def render_deck(slides, out_dir: Path, prefix: str, theme: str):
    for idx, slide in enumerate(slides, start=1):
        html_path = HTML_DIR / f"{prefix}_slide_{idx:02d}.html"
        png_path = out_dir / f"{prefix}_slide_{idx:02d}.png"
        html_path.write_text(build_html(slide, theme), encoding="utf-8")
        cmd = [
            CHROME_PATH,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--window-size=1080,1350",
            "--force-device-scale-factor=1",
            f"--screenshot={str(png_path)}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"Rendered: {png_path}")


if __name__ == "__main__":
    render_deck(IG1_SLIDES, IG1_DIR, "ig1", "dark_gemini")
    render_deck(IG3_SLIDES, IG3_DIR, "ig3", "light_sheets")
    print("ALL_SLIDES_DONE")
