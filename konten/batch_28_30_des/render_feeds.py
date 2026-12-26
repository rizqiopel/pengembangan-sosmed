import subprocess
from pathlib import Path

BASE_DIR = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\batch_28_30_des")
HTML_DIR = BASE_DIR / "_html"
IG1_DIR = BASE_DIR / "b1_ig1_excel_vs_sheets"
IG2_DIR = BASE_DIR / "b1_ig2_apps_script_pemula"

for d in (HTML_DIR, IG1_DIR, IG2_DIR):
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


# ==============================================================================
# 1. B1-IG1: SINGLE CARD CHEAT-SHEET (POSTER INFOGRAFIS KERTAS TERANG #F5F2EA)
# ==============================================================================
B1_IG1_HTML = """<!doctype html>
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
    padding: 52px 56px 46px;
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
    padding: 12px 0;
    font-size: 18px;
    font-weight: 800;
    letter-spacing: 0.8px;
    text-transform: uppercase;
  }
  .masthead .edition {
    background: #D97706;
    color: #FFFFFF;
    padding: 4px 12px;
    border-radius: 6px;
    font-size: 16px;
  }
  .hero {
    margin-top: 18px;
  }
  .hero h1 {
    font-size: 56px;
    line-height: 1.08;
    font-weight: 900;
    letter-spacing: -1.2px;
    color: #111315;
  }
  .hero h1 .stop {
    background: #DC2626;
    color: #FFFFFF;
    padding: 0 14px 4px;
    border-radius: 8px;
    display: inline-block;
    margin-right: 6px;
  }
  .hero p {
    margin-top: 14px;
    font-size: 24px;
    line-height: 1.4;
    color: #374151;
    font-weight: 600;
  }

  .cols {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
    margin-top: 20px;
  }
  .col-card {
    background: #FFFFFF;
    border: 2.5px solid #14171A;
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 6px 6px 0 #14171A;
    display: flex;
    flex-direction: column;
  }
  .col-head {
    padding: 20px 24px;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .excel-head { background: #107C41; }
  .sheets-head { background: #0F9D58; }
  .brand-box {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .app-icon {
    width: 44px; height: 44px;
    background: #FFFFFF;
    border-radius: 10px;
    display: grid;
    place-items: center;
    font-weight: 900;
    font-size: 24px;
  }
  .excel-head .app-icon { color: #107C41; }
  .sheets-head .app-icon { color: #0F9D58; }
  .col-title {
    font-size: 25px;
    font-weight: 900;
    line-height: 1.1;
  }
  .col-sub {
    font-size: 14px;
    font-weight: 700;
    opacity: 0.92;
    margin-top: 3px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }

  /* Mini UI Preview inside each card */
  .mini-ui {
    margin: 18px 20px 10px;
    background: #F8FAFC;
    border: 1.5px solid #CBD5E1;
    border-radius: 12px;
    padding: 12px 14px;
  }
  .ui-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 13px;
    font-weight: 800;
    color: #475569;
    margin-bottom: 8px;
    font-family: Consolas, monospace;
  }
  .mini-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
    font-family: Consolas, monospace;
  }
  .mini-table th {
    background: #E2E8F0;
    color: #1E293B;
    text-align: left;
    padding: 5px 8px;
    border: 1px solid #CBD5E1;
  }
  .mini-table td {
    padding: 5px 8px;
    border: 1px solid #CBD5E1;
    color: #334155;
    background: #FFFFFF;
  }
  .flow-chips {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 4px;
    margin-top: 4px;
  }
  .fchip {
    background: #ECFDF5;
    border: 1.5px solid #059669;
    color: #065F46;
    font-size: 12.5px;
    font-weight: 800;
    padding: 6px 8px;
    border-radius: 8px;
    text-align: center;
    flex: 1;
  }
  .fchip.ai {
    background: #FEF3C7;
    border-color: #D97706;
    color: #92400E;
  }
  .farrow {
    font-weight: 900;
    color: #0F9D58;
    font-size: 16px;
  }

  .points {
    padding: 8px 22px 22px;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .pt {
    display: flex;
    gap: 12px;
    align-items: flex-start;
  }
  .pt-num {
    width: 30px; height: 30px;
    border-radius: 8px;
    font-size: 16px;
    font-weight: 900;
    display: grid;
    place-items: center;
    flex-shrink: 0;
    margin-top: 2px;
  }
  .num-excel { background: #DCFCE7; color: #166534; }
  .num-sheets { background: #D1FAE5; color: #065F46; }
  .pt-text {
    font-size: 19.5px;
    line-height: 1.35;
    color: #1F2937;
    font-weight: 600;
  }
  .pt-text strong {
    font-weight: 800;
    color: #0F172A;
  }

  .verdict {
    margin-top: 20px;
    background: #14171A;
    color: #F9FAFB;
    border-radius: 16px;
    padding: 20px 26px;
    display: flex;
    align-items: center;
    gap: 18px;
  }
  .verdict-tag {
    background: #F59E0B;
    color: #14171A;
    font-weight: 900;
    font-size: 16px;
    padding: 8px 14px;
    border-radius: 8px;
    text-transform: uppercase;
    flex-shrink: 0;
  }
  .verdict-text {
    font-size: 21px;
    line-height: 1.38;
    font-weight: 700;
  }
  .verdict-text span { color: #FCD34D; }

  .footer {
    margin-top: 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 19px;
    font-weight: 800;
    color: #374151;
    border-top: 2px solid #D1CEC5;
    padding-top: 14px;
  }
  .save-pill {
    background: #14171A;
    color: #FFFFFF;
    padding: 8px 18px;
    border-radius: 10px;
    font-size: 18px;
  }
</style>
</head>
<body>
  <div class="page">
    <div>
      <div class="masthead">
        <span>CONTEKAN KERJA CERDAS • @elekngganteng</span>
        <span class="edition">EDISI SIAP KERJA 2027</span>
      </div>

      <div class="hero">
        <h1><span class="stop">STOP</span> Debat Excel vs Google Sheets.</h1>
        <p>Dua-duanya juara kalau dipakai di medan yang tepat. Ini pembagian tugas praktisnya:</p>
      </div>

      <div class="cols">
        <!-- EXCEL CARD -->
        <div class="col-card">
          <div class="col-head excel-head">
            <div class="brand-box">
              <div class="app-icon">X</div>
              <div>
                <div class="col-title">Microsoft Excel</div>
                <div class="col-sub">Raja Data Berat Offline</div>
              </div>
            </div>
          </div>
          <div class="mini-ui">
            <div class="ui-bar">
              <span>Laporan_2027.xlsx</span>
              <span style="color:#107C41;">⚡ 250.000 baris</span>
            </div>
            <table class="mini-table">
              <tr><th>Cabang</th><th>Omzet</th><th>Margin</th></tr>
              <tr><td>Jatim-01</td><td>Rp 482 Jt</td><td>24,8%</td></tr>
              <tr><td>Jatim-02</td><td>Rp 391 Jt</td><td>21,4%</td></tr>
            </table>
          </div>
          <div class="points">
            <div class="pt">
              <div class="pt-num num-excel">1</div>
              <div class="pt-text"><strong>Olah ratusan ribu baris data</strong> yang terasa berat jika dibuka lewat browser.</div>
            </div>
            <div class="pt">
              <div class="pt-num num-excel">2</div>
              <div class="pt-text"><strong>Analisis keuangan kompleks</strong> dengan Pivot Table besar atau Macro VBA lokal.</div>
            </div>
            <div class="pt">
              <div class="pt-num num-excel">3</div>
              <div class="pt-text"><strong>File dikerjakan sendiri</strong> di 1 perangkat tanpa butuh input serentak dari tim.</div>
            </div>
          </div>
        </div>

        <!-- GOOGLE SHEETS + AI CARD -->
        <div class="col-card">
          <div class="col-head sheets-head">
            <div class="brand-box">
              <div class="app-icon">⊞</div>
              <div>
                <div class="col-title">Sheets + AI</div>
                <div class="col-sub">Raja Kolaborasi & Otomasi</div>
              </div>
            </div>
          </div>
          <div class="mini-ui">
            <div class="ui-bar">
              <span>🟢 4 staf edit bareng</span>
              <span style="color:#0F9D58;">Apps Script ON</span>
            </div>
            <div class="flow-chips">
              <div class="fchip">Form</div>
              <div class="farrow">▸</div>
              <div class="fchip">Sheets</div>
              <div class="farrow">▸</div>
              <div class="fchip ai">Gemini</div>
              <div class="farrow">▸</div>
              <div class="fchip">PDF/WA</div>
            </div>
          </div>
          <div class="points">
            <div class="pt">
              <div class="pt-num num-sheets">1</div>
              <div class="pt-text"><strong>Kerja tim real-time</strong> tanpa drama kirim file <em>Revisi_Final_Fix3.xlsx</em>.</div>
            </div>
            <div class="pt">
              <div class="pt-num num-sheets">2</div>
              <div class="pt-text"><strong>Otomasi gratis Apps Script</strong>: isi Form langsung kirim email & buat PDF otomatis.</div>
            </div>
            <div class="pt">
              <div class="pt-num num-sheets">3</div>
              <div class="pt-text"><strong>Tersambung AI di cloud</strong> dan tetap jalan terjadwal meski laptop kamu mati.</div>
            </div>
          </div>
        </div>
      </div>

      <div class="verdict">
        <div class="verdict-tag">RUMUSNYA</div>
        <div class="verdict-text">Hitung data berat sendirian = <span>Excel</span>. Rekap bareng tim & otomasi harian = <span>Google Sheets + Apps Script</span>.</div>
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
# 2. B1-IG2: 6-SLIDE CAROUSEL (OPSI A: DARK WARNING COVER + BRIGHT UI MOCKUPS)
# ==============================================================================
COMMON_CAROUSEL_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px; height: 1350px; overflow: hidden;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  }
  .slide {
    width: 1080px; height: 1350px;
    padding: 56px 64px 50px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .light { background: #F4F6F9; color: #111827; }
  .dark  { background: #121418; color: #F9FAFB; }

  .topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .step-tag {
    font-size: 17px;
    font-weight: 800;
    letter-spacing: 0.6px;
    text-transform: uppercase;
    padding: 8px 16px;
    border-radius: 8px;
  }
  .light .step-tag { background: #DCFCE7; color: #065F46; border: 1.5px solid #86EFAC; }
  .dark .step-tag  { background: #7F1D1D; color: #FECACA; border: 1.5px solid #EF4444; }

  .page-num {
    font-size: 20px;
    font-weight: 800;
    opacity: 0.7;
  }

  h1 {
    font-size: 52px;
    line-height: 1.12;
    font-weight: 900;
    letter-spacing: -1px;
    margin-top: 22px;
  }
  p.lead {
    font-size: 25px;
    line-height: 1.45;
    margin-top: 16px;
    font-weight: 600;
  }
  .light p.lead { color: #374151; }
  .dark p.lead  { color: #D1D5DB; }

  .ui-window {
    background: #FFFFFF;
    color: #0F172A;
    border-radius: 18px;
    border: 2px solid #CBD5E1;
    box-shadow: 0 18px 40px rgba(15, 23, 42, 0.14);
    overflow: hidden;
    margin-top: 26px;
  }
  .dark .ui-window {
    border-color: #334155;
    box-shadow: 0 24px 50px rgba(0, 0, 0, 0.55);
  }
  .win-bar {
    background: #F1F5F9;
    border-bottom: 1.5px solid #E2E8F0;
    padding: 13px 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .dots { display: flex; gap: 8px; }
  .dot { width: 13px; height: 13px; border-radius: 50%; }
  .d-r { background: #EF4444; }
  .d-y { background: #F59E0B; }
  .d-g { background: #10B981; }
  .win-title {
    font-size: 16px;
    font-weight: 700;
    color: #475569;
  }

  .sheet-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 20px;
  }
  .sheet-table th {
    background: #E2E8F0;
    color: #334155;
    padding: 14px 16px;
    text-align: left;
    border: 1px solid #CBD5E1;
    font-weight: 800;
  }
  .sheet-table td {
    padding: 16px;
    border: 1px solid #E2E8F0;
    font-weight: 600;
    color: #1E293B;
  }
  .row-letter {
    background: #F8FAFC !important;
    color: #64748B !important;
    width: 48px;
    text-align: center !important;
    font-weight: 800 !important;
  }
  .pill-done {
    background: #DCFCE7; color: #047857;
    padding: 6px 14px; border-radius: 8px;
    font-weight: 800; display: inline-block;
    border: 1.5px solid #34D399;
  }
  .pill-prog {
    background: #FEF3C7; color: #B45309;
    padding: 6px 14px; border-radius: 8px;
    font-weight: 800; display: inline-block;
  }
  .auto-stamp {
    background: #ECFDF5;
    color: #065F46;
    font-family: Consolas, monospace;
    font-weight: 800;
    border: 2px solid #10B981 !important;
  }

  .foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 18px;
    border-top: 2px solid rgba(148, 163, 184, 0.3);
    font-size: 20px;
    font-weight: 800;
  }
  .cta-btn {
    padding: 10px 22px;
    border-radius: 10px;
    font-size: 19px;
    font-weight: 800;
  }
  .light .cta-btn { background: #0F9D58; color: #FFFFFF; }
  .dark .cta-btn  { background: #F59E0B; color: #111827; }
"""

IG2_SLIDES_HTML = [
    # SLIDE 1: DARK CONTRAST HOOK + BRIGHT FLOATING SHEETS TABLE MOCKUP
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .stop-word {{ background:#EF4444; color:#FFF; padding:0 14px 4px; border-radius:8px; display:inline-block; }}
    .hl-amber {{ color:#FCD34D; }}
    .note-strip {{ background:#064E3B; color:#A7F3D0; padding:14px 20px; font-size:19px; font-weight:700; display:flex; justify-content:space-between; }}
    </style></head><body>
    <div class="slide dark">
      <div>
        <div class="topbar">
          <span class="step-tag">TUTORIAL PEMULA • TANPA CODING</span>
          <span class="page-num">01 / 06</span>
        </div>
        <h1><span class="stop-word">STOP</span> Takut Duluan Sama Google Apps Script!</h1>
        <p class="lead">Cara pasang otomasi pertamamu di Google Sheets pakai bantuan AI. <span class="hl-amber">Cuma 3 menit, tanpa hafal koding.</span></p>

        <div class="ui-window" style="margin-top:36px;">
          <div class="win-bar">
            <div class="dots"><div class="dot d-r"></div><div class="dot d-y"></div><div class="dot d-g"></div></div>
            <div class="win-title">⊞ Data_Tugas_Harian (Google Sheets)</div>
            <div style="color:#059669;font-weight:800;font-size:15px;">⚡ Auto-Timestamp Aktif</div>
          </div>
          <table class="sheet-table">
            <tr><th class="row-letter">#</th><th>C • Nama Tugas</th><th>D • Status</th><th>E • Waktu Selesai</th></tr>
            <tr><td class="row-letter">2</td><td>Rekap Surat Masuk</td><td><span class="pill-done">Selesai ▾</span></td><td class="auto-stamp">29/12/2026 13:30 ✨</td></tr>
            <tr><td class="row-letter">3</td><td>Kirim Invoice Klien</td><td><span class="pill-prog">Proses ▾</span></td><td style="color:#94A3B8;">(otomatis terisi)</td></tr>
            <tr><td class="row-letter">4</td><td>Arsip Nilai Kelas 8</td><td><span class="pill-done">Selesai ▾</span></td><td class="auto-stamp">29/12/2026 13:34 ✨</td></tr>
          </table>
          <div class="note-strip">
            <span>👆 Begitu kolom D diubah jadi "Selesai", jam otomatis muncul!</span>
            <span>Hasil latihan kita →</span>
          </div>
        </div>
      </div>

      <div class="foot">
        <span>@elekngganteng • AI & Google Sheets</span>
        <span class="cta-btn">Geser praktik 3 menit →</span>
      </div>
    </div></body></html>""",

    # SLIDE 2: BRIGHT WORKSPACE — REAL COMMENT QUOTE + PARADIGM SHIFT
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .comment-card {{
      background:#FFFFFF; border:2px solid #CBD5E1; border-radius:18px; padding:26px 28px;
      margin-top:28px; box-shadow: 0 10px 24px rgba(15,23,42,0.06);
    }}
    .cm-user {{ display:flex; align-items:center; gap:14px; margin-bottom:14px; }}
    .avatar {{ width:48px; height:48px; border-radius:50%; background:#1E293B; color:#FFF; display:grid; place-items:center; font-weight:800; font-size:20px; }}
    .cm-text {{ font-size:24px; line-height:1.42; color:#1E293B; font-weight:700; font-style:italic; }}
    .compare-box {{ display:grid; grid-template-columns:1fr; gap:18px; margin-top:26px; }}
    .cmp {{ padding:24px 26px; border-radius:16px; border:2px solid; }}
    .cmp-old {{ background:#FEF2F2; border-color:#FCA5A5; color:#991B1B; }}
    .cmp-new {{ background:#ECFDF5; border-color:#34D399; color:#065F46; }}
    .cmp-label {{ font-size:16px; font-weight:900; text-transform:uppercase; letter-spacing:0.6px; margin-bottom:8px; }}
    .cmp-body {{ font-size:23px; font-weight:800; line-height:1.38; }}
    </style></head><body>
    <div class="slide light">
      <div>
        <div class="topbar">
          <span class="step-tag">MENJAWAB KOMENTAR TEMAN-TEMAN</span>
          <span class="page-num">02 / 06</span>
        </div>
        <h1>"Saya Baru Berani Pakai Rumus Biasa, Takut Buka Apps Script..."</h1>

        <div class="comment-card">
          <div class="cm-user">
            <div class="avatar">💬</div>
            <div>
              <div style="font-weight:800;font-size:19px;">Komentar Audiens di Threads</div>
              <div style="color:#64748B;font-size:16px;font-weight:600;">Topik: Excel vs Google Sheets</div>
            </div>
          </div>
          <div class="cm-text">"Selama ini saya cuma pakai rumus SUM atau VLOOKUP saja mas, belum berani pakai Apps Script karena nggak ngerti coding."</div>
        </div>

        <div class="compare-box">
          <div class="cmp cmp-old">
            <div class="cmp-label">❌ CARA LAMA (BIKIN MUNDUR)</div>
            <div class="cmp-body">Harus belajar bahasa JavaScript dulu dari nol & pusing kalau kurang titik koma.</div>
          </div>
          <div class="cmp cmp-new">
            <div class="cmp-label">✅ CARA SEKARANG (DIBANTU AI)</div>
            <div class="cmp-body">Kamu cukup sebutkan nama tab & urutan kolomnya dalam bahasa Indonesia. Biar Gemini / ChatGPT yang tulis kodenya!</div>
          </div>
        </div>
      </div>

      <div class="foot">
        <span>@elekngganteng</span>
        <span class="cta-btn">Langkah 1: Buka menunya →</span>
      </div>
    </div></body></html>""",

    # SLIDE 3: LANGKAH 1 — GOOGLE SHEETS MENU BAR MOCKUP (EXTENSIONS > APPS SCRIPT)
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .menubar {{
      display:flex; gap:18px; padding:14px 22px; background:#FFFFFF; border-bottom:1.5px solid #E2E8F0;
      font-size:19px; font-weight:600; color:#334155; position:relative;
    }}
    .menu-active {{
      background:#DCFCE7; color:#065F46; font-weight:900; padding:4px 12px; border-radius:6px;
      border:2px solid #10B981;
    }}
    .dropdown-area {{
      position:relative; height:360px; background:#F8FAFC; padding:24px;
      background-image: linear-gradient(to right, #E2E8F0 1px, transparent 1px), linear-gradient(to bottom, #E2E8F0 1px, transparent 1px);
      background-size: 160px 48px;
    }}
    .dropdown-box {{
      position:absolute; left:360px; top:4px; width:340px;
      background:#FFFFFF; border:2px solid #1E293B; border-radius:12px;
      box-shadow: 0 18px 36px rgba(15,23,42,0.18); overflow:hidden;
    }}
    .dd-item {{ padding:14px 18px; font-size:19px; font-weight:600; color:#475569; border-bottom:1px solid #F1F5F9; }}
    .dd-target {{
      padding:16px 18px; font-size:21px; font-weight:900; color:#065F46;
      background:#D1FAE5; display:flex; justify-content:space-between; align-items:center;
      border-top:2px solid #10B981; border-bottom:2px solid #10B981;
    }}
    .badge-free {{ background:#0F9D58; color:#FFF; padding:18px 24px; border-radius:14px; margin-top:24px; font-size:22px; font-weight:700; line-height:1.4; }}
    </style></head><body>
    <div class="slide light">
      <div>
        <div class="topbar">
          <span class="step-tag">LANGKAH 1 DARI 3 • BUKA PINTUNYA</span>
          <span class="page-num">03 / 06</span>
        </div>
        <h1>Klik Menu Extensions ▸ Apps Script</h1>
        <p class="lead">Fitur ini sudah gratis di dalam Google Sheets kamu. Tidak perlu install aplikasi tambahan apa pun.</p>

        <div class="ui-window">
          <div class="win-bar">
            <div class="dots"><div class="dot d-r"></div><div class="dot d-y"></div><div class="dot d-g"></div></div>
            <div class="win-title">⊞ Rekap_Kerja_2027 - Google Sheets</div>
            <div></div>
          </div>
          <div class="menubar">
            <span>File</span><span>Edit</span><span>View</span><span>Insert</span><span>Format</span>
            <span class="menu-active">Extensions (Ekstensi)</span><span>Help</span>
          </div>
          <div class="dropdown-area">
            <div class="dropdown-box">
              <div class="dd-item">Add-ons ▸</div>
              <div class="dd-item">Macros ▸</div>
              <div class="dd-target">
                <span>&lt;&gt; Apps Script</span>
                <span>👆 Klik ini!</span>
              </div>
              <div class="dd-item">AppSheet ▸</div>
            </div>
          </div>
        </div>

        <div class="badge-free">
          💡 Begitu diklik, tab baru editor kode akan terbuka. Biarkan terbuka dulu, sekarang kita minta AI buatkan isinya!
        </div>
      </div>

      <div class="foot">
        <span>@elekngganteng</span>
        <span class="cta-btn">Langkah 2: Contek prompt AI →</span>
      </div>
    </div></body></html>""",

    # SLIDE 4: LANGKAH 2 — GEMINI PROMPT MOCKUP CARD
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .prompt-card {{
      background:#FFFFFF; border:2.5px solid #0284C7; border-radius:18px; overflow:hidden;
      margin-top:26px; box-shadow: 0 16px 36px rgba(2,132,199,0.12);
    }}
    .pr-head {{
      background:#0284C7; color:#FFFFFF; padding:16px 24px;
      display:flex; justify-content:space-between; align-items:center;
      font-weight:800; font-size:19px;
    }}
    .pr-copy {{ background:#E0F2FE; color:#0369A1; padding:6px 14px; border-radius:8px; font-size:16px; font-weight:900; }}
    .pr-body {{
      padding:28px; font-size:23px; line-height:1.52; color:#0F172A; font-weight:600;
      background:#F8FAFC;
    }}
    .hl-slot {{
      background:#FEF3C7; color:#92400E; padding:2px 10px; border-radius:6px;
      border:1.5px solid #F59E0B; font-weight:800;
    }}
    .tips-grid {{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:14px; margin-top:24px; }}
    .tip-pill {{ background:#FFFFFF; border:1.5px solid #CBD5E1; border-radius:12px; padding:16px; }}
    .tip-pill strong {{ display:block; font-size:18px; color:#0284C7; margin-bottom:4px; }}
    .tip-pill span {{ font-size:17px; color:#334155; font-weight:600; }}
    </style></head><body>
    <div class="slide light">
      <div>
        <div class="topbar">
          <span class="step-tag">LANGKAH 2 DARI 3 • SURUH AI TULIS KODENYA</span>
          <span class="page-num">04 / 06</span>
        </div>
        <h1>Ketik Prompt Ini ke Gemini atau ChatGPT</h1>
        <p class="lead">Kuncinya cuma 3: sebut nama tab, sebut huruf kolom pemicu, dan sebut hasil otomatisnya.</p>

        <div class="prompt-card">
          <div class="pr-head">
            <span>✨ Prompt Pembuat Apps Script (Tinggal Contek)</span>
            <span class="pr-copy">📋 SIAP COPY</span>
          </div>
          <div class="pr-body">
            "Buatkan kode Google Apps Script sederhana untuk tab Google Sheets bernama <span class="hl-slot">Data_Tugas</span>.<br><br>
            Jika sel di <span class="hl-slot">Kolom D (mulai baris 2)</span> saya ubah nilainya menjadi kata <span class="hl-slot">Selesai</span>, otomatis isikan tanggal dan jam sekarang (WIB) di <span class="hl-slot">Kolom E</span> pada baris yang sama.<br><br>
            Berikan kode lengkap yang siap langsung di-paste."
          </div>
        </div>

        <div class="tips-grid">
          <div class="tip-pill">
            <strong>1. Nama Tab</strong>
            <span>Samakan persis dengan tulisan tab di kiri bawah Sheets.</span>
          </div>
          <div class="tip-pill">
            <strong>2. Kolom Pemicu</strong>
            <span>Sebut huruf kolomnya (misal Kolom D).</span>
          </div>
          <div class="tip-pill">
            <strong>3. Kolom Hasil</strong>
            <span>Sebut hasil otomatis mau muncul di mana.</span>
          </div>
        </div>
      </div>

      <div class="foot">
        <span>@elekngganteng</span>
        <span class="cta-btn">Langkah 3: Tempel & simpan →</span>
      </div>
    </div></body></html>""",

    # SLIDE 5: LANGKAH 3 — CODE EDITOR + CTRL+S + WORKING RESULT
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .editor {{ background:#0F172A; color:#E2E8F0; border-radius:18px; overflow:hidden; margin-top:24px; border:2px solid #334155; }}
    .ed-toolbar {{
      background:#1E293B; padding:14px 22px; display:flex; align-items:center; justify-content:space-between;
      border-bottom:1.5px solid #334155;
    }}
    .save-btn {{
      background:#F59E0B; color:#111827; padding:8px 18px; border-radius:8px;
      font-weight:900; font-size:18px;
    }}
    .code-area {{
      padding:22px 26px; font-family:Consolas, monospace; font-size:20px; line-height:1.55;
    }}
    .kw {{ color:#38BDF8; }} .str {{ color:#6EE7B7; }} .cm {{ color:#94A3B8; }}
    .step-boxes {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; margin-top:22px; }}
    .sbox {{ background:#FFFFFF; border:2px solid #10B981; border-radius:16px; padding:20px 22px; }}
    .sbox-num {{ font-size:16px; font-weight:900; color:#059669; text-transform:uppercase; margin-bottom:6px; }}
    .sbox-txt {{ font-size:21px; font-weight:700; color:#0F172A; line-height:1.38; }}
    </style></head><body>
    <div class="slide light">
      <div>
        <div class="topbar">
          <span class="step-tag">LANGKAH 3 DARI 3 • TEMPEL & SIMPAN</span>
          <span class="page-num">05 / 06</span>
        </div>
        <h1>Hapus Kode Bawaan, Paste, Lalu Tekan Ctrl + S</h1>
        <p class="lead">Untuk fungsi <strong>onEdit</strong> seperti ini, begitu disimpan dia langsung aktif otomatis setiap kali kamu mengedit tabel!</p>

        <div class="editor">
          <div class="ed-toolbar">
            <span style="font-weight:800;font-size:18px;color:#CBD5E1;">📄 Kode.gs • Apps Script Editor</span>
            <span class="save-btn">💾 Klik Save (Ctrl + S)</span>
          </div>
          <div class="code-area">
            <span class="cm">// Hapus function myFunction() bawaan, tempel kode AI:</span><br>
            <span class="kw">function</span> onEdit(e) &#123;<br>
            &nbsp;&nbsp;<span class="kw">const</span> sh = e.source.getActiveSheet();<br>
            &nbsp;&nbsp;<span class="kw">if</span> (sh.getName() !== <span class="str">"Data_Tugas"</span>) <span class="kw">return</span>;<br>
            &nbsp;&nbsp;<span class="kw">if</span> (e.range.columnStart === 4 &amp;&amp; e.value === <span class="str">"Selesai"</span>) &#123;<br>
            &nbsp;&nbsp;&nbsp;&nbsp;sh.getRange(e.range.rowStart, 5).setValue(<span class="kw">new</span> Date());<br>
            &nbsp;&nbsp;&#125;<br>
            &#125;
          </div>
        </div>

        <div class="step-boxes">
          <div class="sbox">
            <div class="sbox-num">✅ TES LANGSUNG DI SHEETS</div>
            <div class="sbox-txt">Balik ke tab Data_Tugas, ketik kata <strong>Selesai</strong> di Kolom D baris ke-2.</div>
          </div>
          <div class="sbox">
            <div class="sbox-num">⚡ HASIL OTOMATIS</div>
            <div class="sbox-txt">Kolom E langsung terisi tanggal & jam detik itu juga tanpa rumus manual!</div>
          </div>
        </div>
      </div>

      <div class="foot">
        <span>@elekngganteng</span>
        <span class="cta-btn">Mau ide otomasi lainnya? →</span>
      </div>
    </div></body></html>""",

    # SLIDE 6: CTA CARD — RECAP + KOMEN "SKRIP"
    f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{COMMON_CAROUSEL_CSS}
    .recap {{
      background:#FFFFFF; border:2px solid #CBD5E1; border-radius:18px; padding:24px 28px; margin-top:26px;
      display:flex; flex-direction:column; gap:14px;
    }}
    .rc-row {{ display:flex; align-items:center; gap:16px; font-size:22px; font-weight:700; color:#1E293B; }}
    .rc-badge {{ background:#DCFCE7; color:#065F46; font-weight:900; padding:6px 14px; border-radius:8px; font-size:18px; }}
    .cta-hero {{
      margin-top:26px; background:#121418; color:#FFFFFF; border-radius:20px; padding:34px 36px;
      text-align:center;
    }}
    .kw-box {{
      display:inline-block; margin:18px 0 12px; background:#10B981; color:#111827;
      font-size:44px; font-weight:900; padding:12px 36px; border-radius:14px; letter-spacing:1px;
    }}
    </style></head><body>
    <div class="slide light">
      <div>
        <div class="topbar">
          <span class="step-tag">RANGKUMAN & LATIHAN LANJUTAN</span>
          <span class="page-num">06 / 06</span>
        </div>
        <h1>Sekali Berhasil, Kamu Bakal Ketagihan Otomasi!</h1>

        <div class="recap">
          <div class="rc-row"><span class="rc-badge">01</span><span>Buka Google Sheets ▸ Extensions ▸ Apps Script</span></div>
          <div class="rc-row"><span class="rc-badge">02</span><span>Minta Gemini / ChatGPT tuliskan kodenya sesuai kolom</span></div>
          <div class="rc-row"><span class="rc-badge">03</span><span>Paste ▸ tekan Ctrl + S ▸ otomasi langsung jalan!</span></div>
        </div>

        <div class="cta-hero">
          <div style="font-size:26px;font-weight:800;color:#E2E8F0;">Mau 5 Contoh Prompt Otomasi Pemula Lainnya?<br><span style="font-size:20px;color:#94A3B8;font-weight:600;">(Kirim email otomatis, cetak PDF, pengingat WA, dll.)</span></div>
          <div class="kw-box">KOMEN "SKRIP"</div>
          <div style="font-size:21px;font-weight:700;color:#A7F3D0;">📌 Jangan lupa Save dulu panduan ini biar gampang dipraktikkan!</div>
        </div>
      </div>

      <div class="foot">
        <span>@elekngganteng • Follow buat tips AI & Sheets harian</span>
        <span class="cta-btn">Save & Komen "SKRIP" 👇</span>
      </div>
    </div></body></html>""",
]


if __name__ == "__main__":
    render_png("b1_ig1_slide_01.html", B1_IG1_HTML, IG1_DIR / "b1_ig1_slide_01.png")
    for idx, html in enumerate(IG2_SLIDES_HTML, start=1):
        num = f"{idx:02d}"
        render_png(f"b1_ig2_slide_{num}.html", html, IG2_DIR / f"b1_ig2_slide_{num}.png")
    print("DONE_FEEDS_RENDER")
