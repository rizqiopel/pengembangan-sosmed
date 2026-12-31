import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\batch_31_des_2_jan")
HTML_DIR = BASE_DIR / "_html"
STILLS_DIR = BASE_DIR / "_stills"
IG1_DIR = BASE_DIR / "b2_ig1_ai_ke_tabel"
IG2_DIR = BASE_DIR / "b2_ig2_reset_kerja_2027"
IG5_DIR = BASE_DIR / "b2_ig5_5_rumus_sheets"
IG6_DIR = BASE_DIR / "b2_ig6_ekspor_pdf_apps_script"

for d in (HTML_DIR, STILLS_DIR, IG1_DIR, IG2_DIR, IG5_DIR, IG6_DIR):
    d.mkdir(parents=True, exist_ok=True)

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def render_png(html_name: str, html_content: str, out_png: Path, w: int = 1080, h: int = 1350):
    html_path = HTML_DIR / html_name
    html_path.write_text(html_content, encoding="utf-8")
    subprocess.run(
        [
            CHROME_PATH,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--window-size={w},{h}",
            f"--screenshot={out_png}",
            html_path.as_uri(),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"[OK] {out_png.name} ({out_png.stat().st_size // 1024} KB)")


def make_contact_sheet(pngs: list[Path], out_jpg: Path, cols: int = 3):
    imgs = [Image.open(p).convert("RGB") for p in pngs]
    tw, th = 540, 675
    pad = 16
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (24, 28, 36))
    draw = ImageDraw.Draw(sheet)
    for i, im in enumerate(imgs):
        r, c = divmod(i, cols)
        x = pad + c * (tw + pad)
        y = pad + r * (th + pad)
        sheet.paste(im.resize((tw, th), Image.Resampling.LANCZOS), (x, y))
        draw.rectangle((x, y, x + 108, y + 32), fill=(15, 23, 42))
        draw.text((x + 12, y + 8), f"Slide {i + 1:02d}", fill=(255, 255, 255))
    sheet.save(out_jpg, quality=90)
    print(f"[SHEET] {out_jpg.name} ({out_jpg.stat().st_size // 1024} KB)")


# ==============================================================================
# 1. B2-IG1: SINGLE CARD — 4 KATA KUNCI OUTPUT AI RAPI MASUK TABEL
# ==============================================================================
B2_IG1_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px; height: 1350px; overflow: hidden;
    background: #F5F2EA;
    color: #14171A;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  }
  .page {
    width: 1080px; height: 1350px;
    padding: 48px 54px 42px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .masthead {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 4px solid #14171A;
    border-bottom: 2px solid #14171A;
    padding: 11px 0;
    font-size: 17px;
    font-weight: 800;
    letter-spacing: 0.7px;
    text-transform: uppercase;
  }
  .masthead .edition {
    background: #0F9D58;
    color: #FFFFFF;
    padding: 4px 12px;
    border-radius: 6px;
    font-size: 15px;
  }
  .hero { margin-top: 16px; }
  .hero h1 {
    font-size: 48px;
    line-height: 1.09;
    font-weight: 900;
    letter-spacing: -1.1px;
    color: #111315;
  }
  .hero h1 .stop {
    background: #DC2626;
    color: #FFFFFF;
    padding: 0 13px 4px;
    border-radius: 8px;
    display: inline-block;
    margin-right: 6px;
  }
  .hero p {
    margin-top: 12px;
    font-size: 22px;
    line-height: 1.38;
    color: #374151;
    font-weight: 600;
  }
  .grid-4 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
    margin-top: 18px;
  }
  .kcard {
    background: #FFFFFF;
    border: 2.5px solid #14171A;
    border-radius: 16px;
    padding: 18px 20px;
    box-shadow: 6px 6px 0 #14171A;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .khead {
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .knum {
    width: 34px; height: 34px;
    border-radius: 8px;
    background: #14171A;
    color: #FCD34D;
    font-size: 19px;
    font-weight: 900;
    display: grid;
    place-items: center;
    flex-shrink: 0;
  }
  .ktag {
    font-size: 13px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    padding: 4px 9px;
    border-radius: 6px;
  }
  .t-green { background: #DCFCE7; color: #065F46; }
  .t-blue  { background: #DBEAFE; color: #1E40AF; }
  .t-amber { background: #FEF3C7; color: #92400E; }
  .t-dark  { background: #E0E7FF; color: #3730A3; }
  .ktitle {
    font-size: 23px;
    font-weight: 900;
    color: #0F172A;
    line-height: 1.18;
    font-family: Consolas, 'Segoe UI', monospace;
  }
  .kdesc {
    font-size: 17.5px;
    line-height: 1.38;
    color: #334155;
    font-weight: 600;
  }
  .mini-code {
    background: #0F172A;
    color: #A7F3D0;
    border-radius: 10px;
    padding: 10px 12px;
    font-family: Consolas, monospace;
    font-size: 13.5px;
    line-height: 1.45;
  }
  .mini-code .muted { color: #94A3B8; }
  .mini-btn {
    background: #ECFDF5;
    border: 2px solid #059669;
    color: #065F46;
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 16px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  .preview-strip {
    margin-top: 18px;
    background: #FFFFFF;
    border: 2.5px solid #14171A;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 6px 6px 0 #14171A;
  }
  .ps-bar {
    background: #0F9D58;
    color: #FFFFFF;
    padding: 10px 18px;
    font-size: 16px;
    font-weight: 800;
    display: flex;
    justify-content: space-between;
  }
  .ps-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 17px;
  }
  .ps-table th {
    background: #E2E8F0;
    color: #1E293B;
    text-align: left;
    padding: 10px 14px;
    border: 1px solid #CBD5E1;
    font-weight: 800;
  }
  .ps-table td {
    padding: 10px 14px;
    border: 1px solid #E2E8F0;
    font-weight: 600;
    color: #1E293B;
  }
  .pill-ok {
    background: #DCFCE7;
    color: #065F46;
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 14px;
    font-weight: 800;
  }

  .verdict {
    margin-top: 16px;
    background: #14171A;
    color: #F8FAFC;
    border-radius: 14px;
    padding: 16px 22px;
    display: flex;
    align-items: center;
    gap: 16px;
  }
  .v-badge {
    background: #F59E0B;
    color: #14171A;
    font-weight: 900;
    font-size: 15px;
    padding: 7px 12px;
    border-radius: 8px;
    flex-shrink: 0;
  }
  .v-txt { font-size: 19px; font-weight: 700; line-height: 1.35; }
  .v-txt span { color: #FCD34D; }

  .footer {
    margin-top: 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 18px;
    font-weight: 800;
    color: #374151;
    border-top: 2px solid #D1CEC5;
    padding-top: 12px;
  }
  .save-pill {
    background: #14171A;
    color: #FFFFFF;
    padding: 8px 18px;
    border-radius: 10px;
    font-size: 17px;
  }
</style>
</head>
<body>
  <div class="page">
    <div>
      <div class="masthead">
        <span>CHEAT SHEET AI → SHEETS • @elekngganteng</span>
        <span class="edition">EDISI KERJA RAPI 2027</span>
      </div>

      <div class="hero">
        <h1><span class="stop">STOP</span> Copas Hasil AI Berantakan! 4 Kata Kunci Biar Langsung Rapi Masuk Tabel</h1>
        <p>Tambahkan di akhir prompt supaya tidak menumpuk semua di Kolom A:</p>
      </div>

      <div class="grid-4">
        <div class="kcard">
          <div class="khead">
            <div class="knum">1</div>
            <span class="ktag t-green">Paling Praktis</span>
          </div>
          <div class="ktitle">"Format tabel Markdown"</div>
          <div class="kdesc">AI langsung memisahkan kolom dengan rapi. Tinggal blok tabelnya lalu paste ke Sheets atau Excel.</div>
          <div class="mini-code">| Tgl | Tugas | PIC |<br>| 04/01 | Rekap | Rina |</div>
        </div>

        <div class="kcard">
          <div class="khead">
            <div class="knum">2</div>
            <span class="ktag t-blue">Data Banyak</span>
          </div>
          <div class="ktitle">"Format CSV"</div>
          <div class="kdesc">Paling bersih untuk puluhan baris. Paste ke Sheets lalu klik <strong>Data → Split text to columns</strong>.</div>
          <div class="mini-code">Tgl,Tugas,PIC<br>04/01,Rekap Kas,Budi</div>
        </div>

        <div class="kcard">
          <div class="khead">
            <div class="knum">3</div>
            <span class="ktag t-amber">Anti-Basa-Basi</span>
          </div>
          <div class="ktitle">"Tanpa teks pembuka / penutup"</div>
          <div class="kdesc">Menghapus kalimat <em>"Tentu, ini hasilnya..."</em> yang sering merusak baris pertama tabel.</div>
          <div class="mini-code"><span class="muted">✕ "Tentu, berikut..."</span><br>✓ Langsung header tabel</div>
        </div>

        <div class="kcard">
          <div class="khead">
            <div class="knum">4</div>
            <span class="ktag t-dark">Khusus Gemini</span>
          </div>
          <div class="ktitle">Tombol "Export to Sheets"</div>
          <div class="kdesc">Klik 1 tombol tepat di bawah tabel hasil Gemini — otomatis jadi file Google Sheets baru yang rapi.</div>
          <div class="mini-btn"><span>⊞ Export to Sheets</span><span>1 Klik ▸</span></div>
        </div>
      </div>

      <div class="preview-strip">
        <div class="ps-bar">
          <span>⊞ HASIL TEMPEL DI GOOGLE SHEETS (LANGSUNG TERPISAH PER KOLOM)</span>
          <span>✓ Siap Olah</span>
        </div>
        <table class="ps-table">
          <tr><th>A • Tanggal</th><th>B • Kegiatan</th><th>C • PIC</th><th>D • Status</th></tr>
          <tr><td>04/01/2027</td><td>Rapat Koordinasi Awal Tahun</td><td>Rina</td><td><span class="pill-ok">Belum</span></td></tr>
          <tr><td>05/01/2027</td><td>Rekap Kas Operasional Minggu 1</td><td>Budi</td><td><span class="pill-ok">Proses</span></td></tr>
        </table>
      </div>

      <div class="verdict">
        <div class="v-badge">TIPS</div>
        <div class="v-txt">Tempel kalimat kunci di atas <span>di paling bawah prompt</span> setiap kali butuh output siap masuk spreadsheet.</div>
      </div>
    </div>

    <div class="footer">
      <span>@elekngganteng • AI Praktis & Otomasi Kerja</span>
      <span class="save-pill">📌 Save Contekan Ini</span>
    </div>
  </div>
</body>
</html>
"""


# ==============================================================================
# 2. B2-IG5: SINGLE CARD — 5 RUMUS GOOGLE SHEETS PENYELAMAT 80% REKAP 2027
# ==============================================================================
B2_IG5_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px; height: 1350px; overflow: hidden;
    background: #F5F2EA;
    color: #14171A;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  }
  .page {
    width: 1080px; height: 1350px;
    padding: 48px 54px 42px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .masthead {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 4px solid #14171A;
    border-bottom: 2px solid #14171A;
    padding: 11px 0;
    font-size: 17px;
    font-weight: 800;
    letter-spacing: 0.7px;
    text-transform: uppercase;
  }
  .masthead .edition {
    background: #D97706;
    color: #FFFFFF;
    padding: 4px 12px;
    border-radius: 6px;
    font-size: 15px;
  }
  .hero { margin-top: 16px; }
  .hero h1 {
    font-size: 50px;
    line-height: 1.09;
    font-weight: 900;
    letter-spacing: -1.1px;
    color: #111315;
  }
  .hero h1 .hl {
    background: #0F9D58;
    color: #FFFFFF;
    padding: 0 12px 4px;
    border-radius: 8px;
    display: inline-block;
  }
  .hero p {
    margin-top: 12px;
    font-size: 22px;
    color: #374151;
    font-weight: 600;
  }
  .tbl-wrap {
    margin-top: 20px;
    background: #FFFFFF;
    border: 2.5px solid #14171A;
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 7px 7px 0 #14171A;
  }
  table {
    width: 100%;
    border-collapse: collapse;
  }
  th {
    background: #14171A;
    color: #F8FAFC;
    padding: 16px 18px;
    font-size: 17px;
    font-weight: 800;
    text-align: left;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  td {
    padding: 18px 18px;
    border-bottom: 2px solid #E2E8F0;
    vertical-align: top;
    font-size: 18.5px;
    line-height: 1.35;
    color: #1E293B;
    font-weight: 600;
  }
  tr:last-child td { border-bottom: none; }
  tr:nth-child(even) td { background: #F8FAFC; }
  .fn-badge {
    display: inline-block;
    background: #ECFDF5;
    border: 2px solid #059669;
    color: #065F46;
    font-family: Consolas, monospace;
    font-size: 19px;
    font-weight: 900;
    padding: 6px 11px;
    border-radius: 8px;
  }
  .fn-sub {
    display: block;
    font-family: Consolas, monospace;
    font-size: 13px;
    color: #64748B;
    margin-top: 6px;
    font-weight: 700;
  }
  .case-box {
    background: #FEF3C7;
    color: #78350F;
    padding: 8px 11px;
    border-radius: 8px;
    font-size: 16.5px;
    font-weight: 700;
  }
  .verdict {
    margin-top: 20px;
    background: #14171A;
    color: #F9FAFB;
    border-radius: 16px;
    padding: 19px 24px;
    display: flex;
    align-items: center;
    gap: 16px;
  }
  .v-tag {
    background: #10B981;
    color: #052E16;
    font-weight: 900;
    font-size: 15px;
    padding: 8px 14px;
    border-radius: 8px;
    flex-shrink: 0;
  }
  .v-txt { font-size: 20px; line-height: 1.36; font-weight: 700; }
  .v-txt span { color: #6EE7B7; }
  .footer {
    margin-top: 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 18px;
    font-weight: 800;
    color: #374151;
    border-top: 2px solid #D1CEC5;
    padding-top: 13px;
  }
  .save-pill {
    background: #14171A;
    color: #FFFFFF;
    padding: 8px 18px;
    border-radius: 10px;
    font-size: 17px;
  }
</style>
</head>
<body>
  <div class="page">
    <div>
      <div class="masthead">
        <span>CHEAT SHEET GOOGLE SHEETS 2027</span>
        <span class="edition">@elekngganteng</span>
      </div>

      <div class="hero">
        <h1>Cukup Hafal <span class="hl">5 Rumus</span> Ini — 80% Kerjaan Rekap 2027 Beres!</h1>
        <p>Tidak perlu hafal ratusan formula. Lima rumus ini sudah cukup untuk dashboard kerja harian:</p>
      </div>

      <div class="tbl-wrap">
        <table>
          <tr>
            <th style="width:28%;">Rumus</th>
            <th style="width:36%;">Fungsi Singkat</th>
            <th style="width:36%;">Contoh Kasus Nyata</th>
          </tr>
          <tr>
            <td><span class="fn-badge">FILTER</span><span class="fn-sub">=FILTER(A:E; syarat)</span></td>
            <td>Tarik daftar baris sesuai kriteria secara otomatis ke tab lain.</td>
            <td><div class="case-box">Tampilkan semua tugas khusus bulan <strong>Januari 2027</strong>.</div></td>
          </tr>
          <tr>
            <td><span class="fn-badge">SUMIFS / COUNTIFS</span><span class="fn-sub">Multi-syarat otomatis</span></td>
            <td>Hitung total nominal atau jumlah baris dengan lebih dari 1 syarat.</td>
            <td><div class="case-box">Total kas kategori <strong>"Pengadaan"</strong> status <strong>"Selesai"</strong>.</div></td>
          </tr>
          <tr>
            <td><span class="fn-badge">XLOOKUP</span><span class="fn-sub">Pengganti VLOOKUP</span></td>
            <td>Cari data antar-tab lebih fleksibel (bisa cari ke kiri maupun kanan).</td>
            <td><div class="case-box">Tarik nama PIC atau harga barang otomatis dari tab master.</div></td>
          </tr>
          <tr>
            <td><span class="fn-badge">IFERROR</span><span class="fn-sub">=IFERROR(rumus; 0)</span></td>
            <td>Rapikan error <code>#N/A</code> atau <code>#DIV/0!</code> menjadi kosong atau angka <code>0</code>.</td>
            <td><div class="case-box">Dashboard laporan bersih tanpa teks error warna merah.</div></td>
          </tr>
          <tr>
            <td><span class="fn-badge">UNIQUE</span><span class="fn-sub">=UNIQUE(kolom)</span></td>
            <td>Ambil daftar nilai unik tanpa duplikat secara otomatis & dinamis.</td>
            <td><div class="case-box">Bikin daftar divisi atau kategori untuk dropdown ringkasan.</div></td>
          </tr>
        </table>
      </div>

      <div class="verdict">
        <div class="v-tag">PRO TIP</div>
        <div class="v-txt">Nggak hafal penulisannya? <span>Sebutkan urutan kolommu ke Gemini</span> — biar AI yang menuliskan sintaksnya!</div>
      </div>
    </div>

    <div class="footer">
      <span>Bekal Masuk Kerja Senin, 4 Januari 2027</span>
      <span class="save-pill">📌 Save Contekan Ini</span>
    </div>
  </div>
</body>
</html>
"""


# ==============================================================================
# SHARED CAROUSEL CSS (DARK HOOK SLIDE 1 + BRIGHT WORKSPACE SLIDES 2-6)
# ==============================================================================
COMMON_CAROUSEL_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px; height: 1350px; overflow: hidden;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  }
  .slide {
    width: 1080px; height: 1350px;
    padding: 54px 62px 48px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .light { background: #F4F6F9; color: #111827; }
  .dark  { background: #121418; color: #F9FAFB; }
  .topbar { display: flex; justify-content: space-between; align-items: center; }
  .step-tag {
    font-size: 16.5px; font-weight: 800; letter-spacing: 0.6px;
    text-transform: uppercase; padding: 8px 16px; border-radius: 8px;
  }
  .light .step-tag { background: #DCFCE7; color: #065F46; border: 1.5px solid #86EFAC; }
  .dark .step-tag  { background: #7F1D1D; color: #FECACA; border: 1.5px solid #EF4444; }
  .page-num { font-size: 20px; font-weight: 800; opacity: 0.72; }
  h1 {
    font-size: 50px; line-height: 1.12; font-weight: 900;
    letter-spacing: -1px; margin-top: 22px;
  }
  p.lead { font-size: 24px; line-height: 1.44; margin-top: 16px; font-weight: 600; }
  .light p.lead { color: #374151; }
  .dark p.lead  { color: #D1D5DB; }
  .ui-window {
    background: #FFFFFF; color: #0F172A; border-radius: 18px;
    border: 2px solid #CBD5E1; box-shadow: 0 18px 40px rgba(15,23,42,0.12);
    overflow: hidden; margin-top: 26px;
  }
  .dark .ui-window { border-color: #334155; box-shadow: 0 24px 50px rgba(0,0,0,0.55); }
  .win-bar {
    background: #F1F5F9; border-bottom: 1.5px solid #E2E8F0;
    padding: 13px 20px; display: flex; align-items: center; justify-content: space-between;
  }
  .dots { display: flex; gap: 8px; }
  .dot { width: 13px; height: 13px; border-radius: 50%; }
  .d-r { background: #EF4444; } .d-y { background: #F59E0B; } .d-g { background: #10B981; }
  .win-title { font-size: 16px; font-weight: 700; color: #475569; }
  .foot {
    display: flex; justify-content: space-between; align-items: center;
    padding-top: 18px; border-top: 2px solid rgba(148,163,184,0.32);
    font-size: 20px; font-weight: 800;
  }
  .cta-btn { padding: 11px 22px; border-radius: 10px; font-size: 19px; font-weight: 800; }
  .light .cta-btn { background: #0F9D58; color: #FFFFFF; }
  .dark .cta-btn  { background: #F59E0B; color: #111827; }
  .stop-word { background:#EF4444; color:#FFF; padding:0 14px 4px; border-radius:8px; display:inline-block; }
  .hl-amber { color:#FCD34D; }
"""

# ==============================================================================
# 3. B2-IG2: CAROUSEL 6-SLIDE — 5 RESET KERJA 20 MENIT JELANG 2027
# ==============================================================================
IG2_SLIDES_HTML = [
    # Slide 1
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .split {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; padding:24px; background:#0F172A; }}
    .pane {{ border-radius:14px; padding:18px; font-family:Consolas, monospace; font-size:16.5px; line-height:1.75; }}
    .bad {{ background:#2B1416; border:2px solid #EF4444; color:#FECACA; }}
    .good {{ background:#0B261C; border:2px solid #10B981; color:#A7F3D0; }}
    .ptitle {{ font-family:'Segoe UI',sans-serif; font-weight:900; font-size:17px; margin-bottom:10px; text-transform:uppercase; letter-spacing:0.6px; }}
    </style></head><body><div class="slide dark"><div>
      <div class="topbar"><span class="step-tag">RESET KERJA • TAHUN BARU 2027</span><span class="page-num">01 / 06</span></div>
      <h1><span class="stop-word">STOP</span> Bawa Kebiasaan File Berantakan 2026 ke Tahun Baru!</h1>
      <p class="lead">Luangkan 20 menit sore ini untuk <span class="hl-amber">5 reset kerja sederhana</span> agar awal Januari langsung jalan enteng.</p>
      <div class="ui-window" style="margin-top:38px;">
        <div class="win-bar"><div class="dots"><div class="dot d-r"></div><div class="dot d-y"></div><div class="dot d-g"></div></div><div class="win-title">📁 Folder_Kerja (Sebelum vs Sesudah)</div><div style="font-size:14px;font-weight:800;color:#64748B;">20 Menit</div></div>
        <div class="split">
          <div class="pane bad"><div class="ptitle" style="color:#FCA5A5;">✕ Kebiasaan 2026</div>Laporan_Final.xlsx<br>Laporan_Final_Rev2.xlsx<br>Fix_Banget_OK.xlsx<br>Rekap_Des_ASLI.xlsx</div>
          <div class="pane good"><div class="ptitle" style="color:#6EE7B7;">✓ Reset 2027</div>📁 ARSIP_2026/<br>2027-01_Kas_Kantor.xlsx<br>Sistem_Rekap_2027<br>Prompt_Andalan.gdoc</div>
        </div>
      </div>
    </div><div class="foot"><span>@elekngganteng • AI & Otomasi Kerja</span><span class="cta-btn">Geser 5 resetnya →</span></div></div></body></html>""",

    # Slide 2
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .fitem {{ display:flex; justify-content:space-between; align-items:center; padding:18px 24px; border-bottom:1.5px solid #E2E8F0; font-size:21px; font-weight:700; }}
    .fitem:last-child {{ border-bottom:none; }}
    .fbadge {{ font-size:15px; font-weight:800; padding:5px 12px; border-radius:999px; }}
    .fb-old {{ background:#F1F5F9; color:#475569; }}
    .fb-new {{ background:#DCFCE7; color:#065F46; }}
    .tip-box {{ margin-top:26px; background:#FEF3C7; border:2px solid #F59E0B; border-radius:16px; padding:22px 26px; font-size:22px; font-weight:700; color:#78350F; line-height:1.4; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">RESET 1 DARI 5 • ±3 MENIT</span><span class="page-num">02 / 06</span></div>
      <h1>Arsipkan Semua File 2026 ke 1 Folder Khusus</h1>
      <p class="lead">Jangan hapus file lama, tapi <strong>pisahkan dari pandangan</strong> supaya folder utama Januari 2027 benar-benar bersih.</p>
      <div class="ui-window" style="margin-top:34px;">
        <div class="win-bar"><div class="dots"><div class="dot d-r"></div><div class="dot d-y"></div><div class="dot d-g"></div></div><div class="win-title">💻 Documents / Kerja_Utama</div><div style="font-size:15px;color:#059669;font-weight:800;">Bersih & Fokus</div></div>
        <div class="fitem"><span>📦 ARSIP_2026 <small style="color:#64748B;font-weight:600;">(semua file lama pindah ke sini)</small></span><span class="fbadge fb-old">Read-only</span></div>
        <div class="fitem"><span>📁 2027_01_Administrasi</span><span class="fbadge fb-new">Aktif</span></div>
        <div class="fitem"><span>📁 2027_02_Laporan_Bulanan</span><span class="fbadge fb-new">Aktif</span></div>
        <div class="fitem"><span>📁 2027_03_Template_dan_SOP</span><span class="fbadge fb-new">Aktif</span></div>
      </div>
      <div class="tip-box">💡 <strong>Aturan cepat:</strong> Kalau file 2026 nanti dicari lagi, tinggal ketik namanya di Search — nggak perlu mengotori layar utama setiap pagi.</div>
    </div><div class="foot"><span>@elekngganteng • Reset Kerja 2027</span><span class="cta-btn">Lanjut Reset 2 →</span></div></div></body></html>""",

    # Slide 3
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .formula-bar {{ background:#14171A; color:#FCD34D; padding:22px 26px; border-radius:16px; font-family:Consolas,monospace; font-size:29px; font-weight:900; text-align:center; margin-top:30px; letter-spacing:0.4px; }}
    .cmp-box {{ margin-top:24px; display:flex; flex-direction:column; gap:16px; }}
    .cmp {{ padding:22px 24px; border-radius:16px; border:2.5px solid; font-family:Consolas,monospace; font-size:21px; font-weight:700; line-height:1.65; }}
    .c-bad {{ background:#FEF2F2; border-color:#EF4444; color:#991B1B; }}
    .c-good {{ background:#ECFDF5; border-color:#10B981; color:#065F46; }}
    .clbl {{ font-family:'Segoe UI',sans-serif; font-size:16px; font-weight:900; text-transform:uppercase; margin-bottom:8px; letter-spacing:0.5px; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">RESET 2 DARI 5 • ±4 MENIT</span><span class="page-num">03 / 06</span></div>
      <h1>Kunci Pola Nama File Mulai Hari Pertama</h1>
      <p class="lead">File yang diurutkan otomatis berdasarkan tahun dan bulan jauh lebih cepat ditemukan dalam 3 detik.</p>
      <div class="formula-bar">YYYY-MM_Kategori_NamaFile</div>
      <div class="cmp-box">
        <div class="cmp c-bad">
          <div class="clbl">✕ STOP Pakai Pola Ini (Bikin Bingung)</div>
          Laporan_Final_Fix_Banget.xlsx<br>
          Rekap_Kas_Terbaru_v3_ASLI.xlsx<br>
          Modul_Ajar_Revisi_Senin.pdf
        </div>
        <div class="cmp c-good">
          <div class="clbl">✓ Mulai Gunakan Pola Ini di 2027</div>
          2027-01_Keuangan_KasKantor.xlsx<br>
          2027-01_Surat_EdaranSemester.pdf<br>
          2027-02_Laporan_KegiatanTim.pdf
        </div>
      </div>
    </div><div class="foot"><span>@elekngganteng • Reset Kerja 2027</span><span class="cta-btn">Lanjut Reset 3 →</span></div></div></body></html>""",

    # Slide 4
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .stbl {{ width:100%; border-collapse:collapse; font-size:18.5px; }}
    .stbl th {{ background:#E2E8F0; padding:13px 16px; text-align:left; border:1px solid #CBD5E1; font-weight:800; color:#1E293B; }}
    .stbl td {{ padding:14px 16px; border:1px solid #E2E8F0; font-weight:600; }}
    .tabs {{ display:flex; gap:10px; padding:12px 18px; background:#F1F5F9; border-top:2px solid #CBD5E1; }}
    .tab {{ padding:10px 18px; border-radius:10px; font-size:18px; font-weight:800; }}
    .tab-act {{ background:#FFFFFF; color:#0F9D58; border:2px solid #0F9D58; }}
    .tab-off {{ background:#E2E8F0; color:#475569; }}
    .pill {{ background:#DCFCE7; color:#065F46; padding:4px 12px; border-radius:6px; font-weight:800; font-size:16px; }}
    .note {{ margin-top:24px; background:#EFF6FF; border:2px solid #60A5FA; border-radius:16px; padding:20px 24px; font-size:21px; font-weight:700; color:#1E3A8A; line-height:1.4; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">RESET 3 DARI 5 • ±5 MENIT</span><span class="page-num">04 / 06</span></div>
      <h1>Ganti 12 File Bulanan Jadi 1 Tab Master</h1>
      <p class="lead">Semua input Januari sampai Desember cukup masuk ke <strong>1 tab saja</strong> — laporan bulanan ditarik otomatis di tab sebelahnya.</p>
      <div class="ui-window" style="margin-top:32px;">
        <div class="win-bar"><div class="dots"><div class="dot d-r"></div><div class="dot d-y"></div><div class="dot d-g"></div></div><div class="win-title">⊞ Sistem_Rekap_2027 (Cukup 1 File Setahun)</div><div style="color:#059669;font-weight:800;font-size:15px;">Filter: Januari 2027 ▾</div></div>
        <table class="stbl">
          <tr><th>Tanggal</th><th>Nama Tugas / Transaksi</th><th>Kategori</th><th>Status</th></tr>
          <tr><td>04/01/2027</td><td>Surat Edaran Semester Genap</td><td>Administrasi</td><td><span class="pill">Selesai</span></td></tr>
          <tr><td>07/01/2027</td><td>Tutup Buku Kas Minggu 1</td><td>Keuangan</td><td><span class="pill">Selesai</span></td></tr>
          <tr><td>02/02/2027</td><td>Pelatihan Operator Digital</td><td>Administrasi</td><td><span class="pill">Proses</span></td></tr>
        </table>
        <div class="tabs">
          <div class="tab tab-act">📋 Data_Master_2027</div>
          <div class="tab tab-off">📊 Tab_Ringkasan</div>
        </div>
      </div>
      <div class="note">✅ Saat atasan minta total setahun penuh nanti, kamu tinggal pilih <strong>"Semua Bulan (2027)"</strong> — nol copy-paste manual!</div>
    </div><div class="foot"><span>@elekngganteng • Reset Kerja 2027</span><span class="cta-btn">Lanjut Reset 4 & 5 →</span></div></div></body></html>""",

    # Slide 5
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .rcard {{ background:#FFFFFF; border:2px solid #CBD5E1; border-radius:18px; padding:26px 28px; margin-top:24px; box-shadow:0 12px 28px rgba(15,23,42,0.08); }}
    .rhead {{ display:flex; align-items:center; gap:14px; margin-bottom:12px; }}
    .rbadge {{ background:#0F9D58; color:#FFF; font-size:16px; font-weight:900; padding:6px 13px; border-radius:8px; }}
    .rbadge.amber {{ background:#D97706; }}
    .rtitle {{ font-size:27px; font-weight:900; color:#0F172A; }}
    .rdesc {{ font-size:20.5px; line-height:1.42; color:#334155; font-weight:600; }}
    .rmini {{ margin-top:14px; background:#F8FAFC; border:1.5px solid #CBD5E1; border-radius:12px; padding:14px 18px; font-family:Consolas,monospace; font-size:17.5px; color:#0F172A; font-weight:700; line-height:1.55; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">RESET 4 & 5 • ±8 MENIT</span><span class="page-num">05 / 06</span></div>
      <h1>Simpan Prompt Andalan & Pasang 1 Otomasi Kecil</h1>
      <p class="lead">Dua kebiasaan kecil yang menghemat puluhan jam sepanjang tahun tanpa perlu belajar coding.</p>
      <div class="rcard">
        <div class="rhead"><span class="rbadge">RESET 4</span><div class="rtitle">1 Catatan Khusus 5 Prompt Kerja</div></div>
        <div class="rdesc">Berhenti mengetik ulang prompt dari nol. Simpan 5 template P-T-F paling sering dipakai di 1 sticky note atau Google Docs:</div>
        <div class="rmini">1. Surat resmi &nbsp;•&nbsp; 2. Notulen rapat &nbsp;•&nbsp; 3. Ringkas PDF<br>4. Rumus Sheets &nbsp;•&nbsp; 5. Balas chat sopan</div>
      </div>
      <div class="rcard">
        <div class="rhead"><span class="rbadge amber">RESET 5</span><div class="rtitle">Pasang 1 Otomasi Kecil di Sheets</div></div>
        <div class="rdesc">Cukup mulai dari 1 fitur sederhana: minta Gemini menuliskan kode Apps Script agar <strong>tanggal & jam terisi otomatis</strong> begitu status diubah jadi <code>"Selesai"</code>.</div>
        <div class="rmini" style="color:#065F46;background:#ECFDF5;border-color:#6EE7B7;">Status: "Selesai" ▾ &nbsp;→&nbsp; Waktu: 2027-01-04 10:15 ✨</div>
      </div>
    </div><div class="foot"><span>@elekngganteng • Reset Kerja 2027</span><span class="cta-btn">Lihat Ringkasan →</span></div></div></body></html>""",

    # Slide 6
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .ck {{ display:flex; align-items:center; gap:16px; background:#FFFFFF; border:2px solid #CBD5E1; border-radius:14px; padding:18px 22px; font-size:22px; font-weight:800; color:#0F172A; }}
    .cbox {{ width:36px; height:36px; border-radius:9px; background:#DCFCE7; color:#065F46; display:grid; place-items:center; font-size:22px; font-weight:900; flex-shrink:0; }}
    .cta-panel {{ margin-top:26px; background:#14171A; color:#F8FAFC; border-radius:18px; padding:26px 28px; text-align:center; }}
    .cta-panel h2 {{ font-size:30px; font-weight:900; color:#FCD34D; }}
    .cta-panel p {{ font-size:21px; color:#E2E8F0; margin-top:10px; font-weight:600; line-height:1.4; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">CHECKLIST SIAP 2027</span><span class="page-num">06 / 06</span></div>
      <h1>Cukup 20 Menit Sore Ini, Tahun Baru Lebih Tenang</h1>
      <div style="display:flex;flex-direction:column;gap:14px;margin-top:26px;">
        <div class="ck"><div class="cbox">1</div>Arsipkan seluruh file lama ke 1 folder <code>ARSIP_2026</code></div>
        <div class="ck"><div class="cbox">2</div>Kunci format nama file <code>YYYY-MM_Kategori_Nama</code></div>
        <div class="ck"><div class="cbox">3</div>Ganti 12 file rekap terpisah jadi 1 Tab Master</div>
        <div class="ck"><div class="cbox">4</div>Simpan 5 prompt andalan di 1 catatan khusus</div>
        <div class="ck"><div class="cbox">5</div>Pasang 1 otomasi kecil di Google Sheets (auto-timestamp)</div>
      </div>
      <div class="cta-panel">
        <h2>📌 Save Panduan Ini Sebelum Beberes Laptop!</h2>
        <p>Bagikan ke teman kerja atau grup sekolah yang mau mulai 2027<br>lebih rapi tanpa lembur copy-paste.</p>
      </div>
    </div><div class="foot"><span>@elekngganteng • AI Praktis & Otomasi Kerja</span><span class="cta-btn">Follow untuk tips 2027</span></div></div></body></html>""",
]


# ==============================================================================
# 4. B2-IG6: CAROUSEL 6-SLIDE — TOMBOL 1-KLIK EKSPOR PDF APPS SCRIPT (PINTU GUDANG)
# ==============================================================================
IG6_SLIDES_HTML = [
    # Slide 1
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .menubar {{ background:#F8FAFC; border-bottom:1.5px solid #E2E8F0; padding:12px 20px; display:flex; gap:20px; font-size:17px; font-weight:700; color:#475569; align-items:center; }}
    .m-custom {{ background:#DCFCE7; color:#065F46; border:2px solid #059669; padding:5px 14px; border-radius:8px; font-weight:900; }}
    .dropdown {{ margin:14px 24px 26px 260px; background:#FFFFFF; border:2px solid #0F9D58; border-radius:14px; box-shadow:0 18px 36px rgba(15,23,42,0.18); overflow:hidden; }}
    .dd-item {{ padding:15px 20px; font-size:19.5px; font-weight:700; border-bottom:1px solid #E2E8F0; color:#1E293B; }}
    .dd-item.hi {{ background:#ECFDF5; color:#065F46; font-weight:900; }}
    .dd-item:last-child {{ border-bottom:none; }}
    .note-strip {{ background:#064E3B; color:#A7F3D0; padding:14px 22px; font-size:18.5px; font-weight:700; display:flex; justify-content:space-between; }}
    </style></head><body><div class="slide dark"><div>
      <div class="topbar"><span class="step-tag">APPS SCRIPT PEMULA • GRATIS</span><span class="page-num">01 / 06</span></div>
      <h1><span class="stop-word">JANGAN</span> Print-Save Manual Lagi di Google Sheets!</h1>
      <p class="lead">Cara bikin tombol <span class="hl-amber">"1-Klik Ekspor PDF"</span> A4 Landscape rapi langsung ke Google Drive — pakai bantuan AI.</p>
      <div class="ui-window" style="margin-top:34px;">
        <div class="win-bar"><div class="dots"><div class="dot d-r"></div><div class="dot d-y"></div><div class="dot d-g"></div></div><div class="win-title">⊞ Sistem_Rekap_2027 (Google Sheets)</div><div style="font-size:14px;color:#059669;font-weight:800;">Tanpa Coding</div></div>
        <div class="menubar"><span>File</span><span>Edit</span><span>Data</span><span>Extensions</span><span class="m-custom">⚡ Rekap 2027 ▾</span></div>
        <div class="dropdown">
          <div class="dd-item">📊 Buka Tab Ringkasan</div>
          <div class="dd-item">➕ Tambah Input Hari Ini</div>
          <div class="dd-item hi">📄 Ekspor Ringkasan ke PDF (Drive)</div>
        </div>
        <div class="note-strip"><span>👆 1 klik langsung simpan PDF A4 Landscape rapi!</span><span>Geser panduannya →</span></div>
      </div>
    </div><div class="foot"><span>@elekngganteng • AI & Google Sheets</span><span class="cta-btn">Geser cara buatnya →</span></div></div></body></html>""",

    # Slide 2
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .steps {{ display:flex; flex-direction:column; gap:14px; margin-top:26px; }}
    .st {{ background:#FEF2F2; border:2px solid #FCA5A5; border-radius:14px; padding:18px 22px; font-size:21px; font-weight:700; color:#7F1D1D; display:flex; gap:14px; align-items:center; }}
    .x {{ width:34px; height:34px; border-radius:8px; background:#DC2626; color:#FFF; display:grid; place-items:center; font-weight:900; flex-shrink:0; }}
    .bad-pdf {{ margin-top:24px; background:#FFFFFF; border:2.5px dashed #EF4444; border-radius:16px; padding:22px 26px; display:flex; justify-content:space-between; align-items:center; }}
    .pg {{ width:165px; height:120px; background:#F8FAFC; border:2px solid #94A3B8; border-radius:8px; padding:10px; font-size:13px; color:#64748B; font-weight:800; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">MASALAH LAMA</span><span class="page-num">02 / 06</span></div>
      <h1>Tiap Akhir Bulan Masih Atur Margin PDF Satu-Satu?</h1>
      <p class="lead">Sekali lupa centang <em>Landscape</em> atau <em>Fit to width</em>, tabel laporan langsung kepotong berantakan.</p>
      <div class="steps">
        <div class="st"><div class="x">1</div>Klik <strong>File → Download → PDF</strong> tiap ganti bulan</div>
        <div class="st"><div class="x">2</div>Ubah orientasi ke <strong>Landscape</strong> & atur margin lagi</div>
        <div class="st"><div class="x">3</div>Download ke laptop, rename file, upload ulang ke Drive</div>
      </div>
      <div class="bad-pdf">
        <div>
          <div style="font-size:23px;font-weight:900;color:#991B1B;">⚠️ Hasil Sering Kepotong:</div>
          <div style="font-size:19px;color:#475569;margin-top:6px;font-weight:600;">1 tabel ringkasan malah pecah jadi 3 halaman!</div>
        </div>
        <div style="display:flex;gap:10px;">
          <div class="pg">Hal 1<br><span style="color:#EF4444;">Kolom A-D</span></div>
          <div class="pg">Hal 2<br><span style="color:#EF4444;">Kolom E-F</span></div>
          <div class="pg">Hal 3<br><span style="color:#EF4444;">Sisa 1 baris</span></div>
        </div>
      </div>
    </div><div class="foot"><span>@elekngganteng • Otomasi PDF Sheets</span><span class="cta-btn">Lihat solusinya →</span></div></div></body></html>""",

    # Slide 3
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .flow {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; margin-top:28px; }}
    .fbox {{ background:#FFFFFF; border:2px solid #CBD5E1; border-radius:16px; padding:22px 24px; box-shadow:0 10px 24px rgba(15,23,42,0.06); }}
    .fnum {{ display:inline-block; background:#DCFCE7; color:#065F46; font-weight:900; font-size:16px; padding:5px 12px; border-radius:8px; margin-bottom:10px; }}
    .ftitle {{ font-size:23px; font-weight:900; color:#0F172A; }}
    .fdesc {{ font-size:18.5px; color:#475569; margin-top:6px; font-weight:600; line-height:1.38; }}
    .modal {{ margin-top:26px; background:#FFFFFF; border:2.5px solid #0F9D58; border-radius:18px; padding:24px 28px; box-shadow:0 18px 36px rgba(15,23,42,0.12); }}
    .m-head {{ font-size:22px; font-weight:900; color:#065F46; margin-bottom:10px; }}
    .m-body {{ font-family:Consolas,monospace; font-size:17.5px; background:#ECFDF5; padding:14px 18px; border-radius:10px; color:#064E3B; font-weight:700; line-height:1.5; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">SOLUSI GRATIS</span><span class="page-num">03 / 06</span></div>
      <h1>Cukup 1 Tombol Custom Pakai Google Apps Script</h1>
      <p class="lead">Semua setelan ukuran kertas, orientasi, dan penyimpanan Drive dikunci sekali untuk selamanya.</p>
      <div class="flow">
        <div class="fbox"><div class="fnum">OTOMATIS 1</div><div class="ftitle">Menu Atas Custom</div><div class="fdesc">Menu <strong>⚡ Rekap 2027</strong> muncul sendiri setiap kali file dibuka.</div></div>
        <div class="fbox"><div class="fnum">OTOMATIS 2</div><div class="ftitle">A4 Landscape Rapi</div><div class="fdesc">Terkunci <em>fit to width</em> & tanpa gridlines agar tidak terpotong.</div></div>
        <div class="fbox"><div class="fnum">OTOMATIS 3</div><div class="ftitle">Nama File Dinamis</div><div class="fdesc">Otomatis mengikuti bulan yang sedang dipilih di dashboard.</div></div>
        <div class="fbox"><div class="fnum">OTOMATIS 4</div><div class="ftitle">Simpan ke Drive</div><div class="fdesc">Langsung tersimpan di Google Drive + muncul pop-up link file.</div></div>
      </div>
      <div class="modal">
        <div class="m-head">✅ PDF Berhasil Disimpan di Google Drive!</div>
        <div class="m-body">Nama file: Ringkasan_Rekap_2027_Januari_2027.pdf<br>Link file: https://drive.google.com/file/d/...</div>
      </div>
    </div><div class="foot"><span>@elekngganteng • Otomasi PDF Sheets</span><span class="cta-btn">Ambil prompt-nya →</span></div></div></body></html>""",

    # Slide 4
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .prompt-card {{ margin-top:28px; background:#0F172A; color:#F8FAFC; border-radius:20px; padding:30px 32px; border:2.5px solid #334155; box-shadow:0 18px 40px rgba(15,23,42,0.22); }}
    .p-badge {{ display:inline-block; background:#F59E0B; color:#111827; font-weight:900; font-size:15.5px; padding:6px 14px; border-radius:8px; margin-bottom:18px; letter-spacing:0.5px; }}
    .p-text {{ font-size:24.5px; line-height:1.58; font-weight:600; color:#E2E8F0; }}
    .p-text code {{ background:#1E293B; color:#6EE7B7; padding:2px 8px; border-radius:6px; font-family:Consolas,monospace; font-size:22px; }}
    .tips {{ margin-top:24px; background:#ECFDF5; border:2px solid #10B981; border-radius:16px; padding:20px 24px; font-size:20.5px; font-weight:700; color:#065F46; line-height:1.42; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">PROMPT SIAP COPAS</span><span class="page-num">04 / 06</span></div>
      <h1>Tinggal Minta Gemini / ChatGPT Tulis Kodenya!</h1>
      <p class="lead">Ganti nama tab sesuai file Google Sheets kamu, lalu copy prompt di bawah ini:</p>
      <div class="prompt-card">
        <div class="p-badge">COPY KE GEMINI / CHATGPT</div>
        <div class="p-text">"Buatkan kode Google Apps Script dengan fungsi <code>onOpen()</code> untuk menambah menu <code>⚡ Rekap 2027</code> → <code>Ekspor Ringkasan ke PDF</code>. Ekspor khusus tab <code>Tab_Ringkasan</code> ukuran A4 Landscape, fit to width, tanpa gridlines, lalu simpan ke Google Drive dan tampilkan link file-nya."</div>
      </div>
      <div class="tips">💡 <strong>Tips biar makin akurat:</strong> Kalau mau nama file otomatis ikut isi sel bulan (misal sel <code>C4</code>), tambahkan 1 kalimat: <em>"Beri nama file mengikuti teks di sel C4."</em></div>
    </div><div class="foot"><span>@elekngganteng • Otomasi PDF Sheets</span><span class="cta-btn">Cara pasang 3 menit →</span></div></div></body></html>""",

    # Slide 5
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .code-win {{ background:#1E293B; color:#E2E8F0; padding:20px 24px; font-family:Consolas, 'Segoe UI Emoji', 'Segoe UI', monospace; font-size:17px; line-height:1.65; }}
    .kw {{ color:#93C5FD; font-weight:700; }} .fn {{ color:#FCD34D; font-weight:700; }} .str {{ color:#86EFAC; }}
    .slist {{ margin-top:24px; display:flex; flex-direction:column; gap:14px; }}
    .srow {{ display:flex; gap:16px; align-items:center; background:#FFFFFF; border:2px solid #CBD5E1; border-radius:14px; padding:15px 20px; font-size:20.5px; font-weight:700; color:#1E293B; }}
    .sn {{ width:38px; height:38px; border-radius:9px; background:#0F9D58; color:#FFF; font-weight:900; font-size:20px; display:grid; place-items:center; flex-shrink:0; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">LANGKAH PASANG • 3 MENIT</span><span class="page-num">05 / 06</span></div>
      <h1>Tempel Kode Sekali, Pakai Selamanya</h1>
      <div class="ui-window" style="margin-top:24px;">
        <div class="win-bar"><div class="dots"><div class="dot d-r"></div><div class="dot d-y"></div><div class="dot d-g"></div></div><div class="win-title">⟨/⟩ Code.gs — Apps Script Editor</div><div style="font-size:15px;font-weight:800;color:#059669;">Ctrl + S = Saved</div></div>
        <div class="code-win">
          <span class="kw">function</span> <span class="fn">onOpen</span>() {{<br>
          &nbsp;&nbsp;SpreadsheetApp.getUi()<br>
          &nbsp;&nbsp;&nbsp;&nbsp;.createMenu(<span class="str">'⚡ Rekap 2027'</span>)<br>
          &nbsp;&nbsp;&nbsp;&nbsp;.addItem(<span class="str">'📄 Ekspor Ringkasan ke PDF'</span>, <span class="str">'eksporPdf'</span>)<br>
          &nbsp;&nbsp;&nbsp;&nbsp;.addToUi();<br>
          }}
        </div>
      </div>
      <div class="slist">
        <div class="srow"><div class="sn">1</div>Klik menu atas <strong>Extensions → Apps Script</strong></div>
        <div class="srow"><div class="sn">2</div>Hapus isi lama, paste kode dari AI, tekan <strong>Ctrl + S</strong></div>
        <div class="srow"><div class="sn">3</div><em>Refresh</em> Google Sheets → menu custom langsung muncul</div>
        <div class="srow"><div class="sn">4</div>Klik pertama kali: setujui izin Google Drive cukup 1×</div>
      </div>
    </div><div class="foot"><span>@elekngganteng • Otomasi PDF Sheets</span><span class="cta-btn">Mau versi jadinya? →</span></div></div></body></html>""",

    # Slide 6
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .bundle {{ margin-top:26px; background:#FFFFFF; border:3px solid #0F9D58; border-radius:20px; padding:28px 30px; box-shadow:0 18px 38px rgba(15,157,88,0.12); }}
    .b-tag {{ display:inline-block; background:#DCFCE7; color:#065F46; font-weight:900; font-size:16px; padding:6px 14px; border-radius:999px; margin-bottom:14px; }}
    .b-item {{ font-size:23px; font-weight:700; color:#1E293B; padding:12px 0; border-bottom:1.5px solid #E2E8F0; display:flex; align-items:center; gap:12px; }}
    .b-item:last-child {{ border-bottom:none; }}
    .cta-dark {{ margin-top:28px; background:#14171A; color:#FFFFFF; border-radius:20px; padding:28px 30px; text-align:center; }}
    .kw-pill {{ display:inline-block; background:#F59E0B; color:#111827; font-size:32px; font-weight:900; padding:8px 26px; border-radius:12px; margin:14px 0; letter-spacing:1px; }}
    </style></head><body><div class="slide light"><div>
      <div class="topbar"><span class="step-tag">PAKET GRATIS • SIAP PAKAI</span><span class="page-num">06 / 06</span></div>
      <h1>Nggak Mau Ribet Copas Kode Sendiri?</h1>
      <p class="lead">Semua sudah terpasang rapi di paket gratis <strong>Sistem Rekap 2027</strong> — tinggal impor & pakai.</p>
      <div class="bundle">
        <div class="b-tag">🎁 ISI PAKET GRATIS LENGKAP:</div>
        <div class="b-item">✅ <span>File <strong>Sistem_Rekap_2027.xlsx</strong> (1 Tab Master + Dashboard)</span></div>
        <div class="b-item">✅ <span>Kode Apps Script siap tempel (<em>Auto-Timestamp + 1-Klik PDF</em>)</span></div>
        <div class="b-item">✅ <span>PDF <strong>10 Prompt AI Harian</strong> untuk guru, admin & UMKM</span></div>
      </div>
      <div class="cta-dark">
        <div style="font-size:23px;font-weight:700;color:#E2E8F0;">📌 Save postingan ini & tulis di komentar:</div>
        <div class="kw-pill">"MAU"</div>
        <div style="font-size:19.5px;color:#94A3B8;font-weight:600;">Nanti saya kirim akses paket gratisnya untuk bekal Senin 4 Januari!</div>
      </div>
    </div><div class="foot"><span>@elekngganteng • AI Praktis & Otomasi Kerja</span><span class="cta-btn">Komen "MAU" 👇</span></div></div></body></html>""",
]


def main():
    render_png("b2_ig1_slide_01.html", B2_IG1_HTML, IG1_DIR / "b2_ig1_slide_01.png")
    render_png("b2_ig5_slide_01.html", B2_IG5_HTML, IG5_DIR / "b2_ig5_slide_01.png")

    ig2_paths = []
    for idx, html in enumerate(IG2_SLIDES_HTML, start=1):
        out = IG2_DIR / f"b2_ig2_slide_{idx:02d}.png"
        render_png(f"b2_ig2_slide_{idx:02d}.html", html, out)
        ig2_paths.append(out)
    make_contact_sheet(ig2_paths, STILLS_DIR / "sheet_b2_ig2.jpg")

    ig6_paths = []
    for idx, html in enumerate(IG6_SLIDES_HTML, start=1):
        out = IG6_DIR / f"b2_ig6_slide_{idx:02d}.png"
        render_png(f"b2_ig6_slide_{idx:02d}.html", html, out)
        ig6_paths.append(out)
    make_contact_sheet(ig6_paths, STILLS_DIR / "sheet_b2_ig6.jpg")

    print("Selesai render 14 PNG feed statis IG + 2 contact sheets!")


if __name__ == "__main__":
    main()
