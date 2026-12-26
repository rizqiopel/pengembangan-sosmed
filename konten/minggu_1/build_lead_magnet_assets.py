import subprocess
from pathlib import Path

BASE = Path(r"H:\01_Projects\00_pengembangan_sosmed\konten\minggu_1")
HTML_DIR = BASE / "_html"
HTML_DIR.mkdir(parents=True, exist_ok=True)
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

HERO_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1200px; height: 675px; overflow: hidden;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background: linear-gradient(135deg, #0b132b 0%, #111f3f 55%, #0f172a 100%);
    color: #f8fafc;
  }
  .wrap {
    width: 1200px; height: 675px;
    padding: 54px 64px;
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 42px;
    align-items: center;
    position: relative;
  }
  .glow1 {
    position: absolute; right: -80px; top: -80px; width: 460px; height: 460px;
    background: radial-gradient(circle, rgba(56,189,248,0.28) 0%, rgba(0,0,0,0) 70%);
  }
  .glow2 {
    position: absolute; left: -60px; bottom: -100px; width: 420px; height: 420px;
    background: radial-gradient(circle, rgba(16,185,129,0.22) 0%, rgba(0,0,0,0) 70%);
  }
  .left { position: relative; z-index: 2; display: flex; flex-direction: column; gap: 22px; }
  .badge {
    display: inline-flex; align-items: center; gap: 10px; align-self: flex-start;
    padding: 9px 18px; border-radius: 999px;
    background: rgba(16,185,129,0.18); border: 1.5px solid rgba(52,211,153,0.5);
    color: #6ee7b7; font-size: 16px; font-weight: 800; letter-spacing: 1px; text-transform: uppercase;
  }
  h1 { font-size: 46px; line-height: 1.14; font-weight: 900; letter-spacing: -0.8px; }
  h1 span { color: #38bdf8; }
  .sub { font-size: 20px; line-height: 1.5; color: #cbd5e1; max-width: 580px; }
  .pills { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 4px; }
  .pill {
    padding: 9px 16px; border-radius: 12px;
    background: rgba(255,255,255,0.07); border: 1px solid rgba(255,255,255,0.14);
    font-size: 16px; font-weight: 700; color: #e2e8f0;
  }
  .author {
    margin-top: 10px; font-size: 16px; color: #94a3b8; font-weight: 600;
  }
  .author strong { color: #f8fafc; }

  .right { position: relative; z-index: 2; display: flex; flex-direction: column; gap: 16px; }
  .card {
    background: #ffffff; color: #0f172a;
    border-radius: 20px; padding: 20px 22px;
    box-shadow: 0 20px 45px rgba(0,0,0,0.35);
  }
  .card-head {
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: 12px;
  }
  .card-tag {
    font-size: 12px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.8px;
    padding: 5px 10px; border-radius: 8px;
  }
  .tag-green { background: #dcfce7; color: #047857; }
  .tag-blue { background: #e0f2fe; color: #0369a1; }
  .card-title { font-size: 19px; font-weight: 800; margin-bottom: 10px; }
  .row {
    display: flex; justify-content: space-between; align-items: center;
    padding: 8px 10px; border-radius: 10px; background: #f8fafc; margin-bottom: 6px;
    font-size: 14px; font-weight: 600; color: #334155;
  }
  .st-done { background: #dcfce7; color: #047857; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 800; }
  .st-prog { background: #fef3c7; color: #b45309; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 800; }
  .prompt-line {
    font-size: 13.5px; line-height: 1.45; color: #334155;
    background: #f1f5f9; border-left: 4px solid #0284c7;
    padding: 10px 12px; border-radius: 8px; font-family: Consolas, monospace;
  }
</style>
</head>
<body>
  <div class="wrap">
    <div class="glow1"></div>
    <div class="glow2"></div>
    <div class="left">
      <div class="badge">🎁 100% GRATIS • SIAP PAKAI</div>
      <h1>Paket <span>10 Prompt AI</span> + Template Google Sheets</h1>
      <div class="sub">Bantu admin, guru, staf kantor, &amp; UMKM kerja lebih rapi, cepat, dan bebas lembur — tinggal copy-paste tanpa ribet.</div>
      <div class="pills">
        <div class="pill">✅ 10 Prompt Rumus P-T-F</div>
        <div class="pill">✅ Template Sheets Otomatis</div>
        <div class="pill">✅ Bonus Apps Script</div>
      </div>
      <div class="author">Disusun oleh <strong>Ahmad Syarifuddin</strong> • @elekngganteng • rizqiopel.my.id</div>
    </div>
    <div class="right">
      <div class="card">
        <div class="card-head">
          <div class="card-tag tag-green">GOOGLE SHEETS + APPS SCRIPT</div>
          <div style="font-size:12px;font-weight:700;color:#059669;">Auto-Timestamp ⚡</div>
        </div>
        <div class="card-title">Rekap Tugas Harian Otomatis</div>
        <div class="row"><span>Rekap laporan bulanan</span><span class="st-done">Selesai • 09:14</span></div>
        <div class="row"><span>Kirim surat undangan</span><span class="st-prog">Proses</span></div>
        <div class="row"><span>Update data siswa/klien</span><span class="st-done">Selesai • 10:32</span></div>
      </div>
      <div class="card">
        <div class="card-head">
          <div class="card-tag tag-blue">10 PROMPT AI SIAP COPY</div>
          <div style="font-size:12px;font-weight:700;color:#0284c7;">Gemini / ChatGPT / Claude</div>
        </div>
        <div class="prompt-line">
          Bertindaklah sebagai staf administrasi rapi.<br>
          Buatkan draf [surat/notulen/rumus Sheets] untuk [target] dalam format [tabel/1 halaman]...
        </div>
      </div>
    </div>
  </div>
</body>
</html>
"""

PROMPTS = [
    ("1. Bikin Surat Resmi / Undangan Rapi dalam 30 Detik",
     """Bertindaklah sebagai staf administrasi yang rapi dan menguasai bahasa Indonesia baku.
Buatkan draf surat [undangan rapat / pemberitahuan / permohonan izin] untuk [target penerima, mis. wali murid / tim internal / mitra UMKM].
Detail penting:
- Hari/Tanggal: [isi tanggal]
- Waktu: [isi jam]
- Tempat: [isi tempat]
- Agenda utama: [isi 2-3 poin agenda]
Format: maksimal 1 halaman, bahasa sopan dan tidak bertele-tele, sertakan tabel singkat untuk rincian jadwal."""),
    ("2. Ringkas Notulen Rapat & Daftar Tugas (Action Items)",
     """Bertindaklah sebagai sekretaris profesional.
Saya akan menempelkan catatan mentah hasil rapat di bawah ini. Tugasmu:
1. Ringkas keputusan utama dalam maksimal 5 poin.
2. Buat tabel Action Items berisi kolom: Tugas | Penanggung Jawab | Target Selesai.
3. Tandai hal yang masih belum diputuskan sebagai "Perlu Follow-Up".
Catatan rapat: [tempel catatan mentah di sini — samarkan nama/data sensitif jika perlu]"""),
    ("3. Balas Chat Pelanggan / Wali Murid / Klien dengan Sopan",
     """Bertindaklah sebagai customer service yang ramah, tenang, dan solutif.
Buatkan 3 opsi balasan WhatsApp (santai sopan, semi-formal, dan formal) untuk pesan berikut:
"[tempel pesan yang diterima]"
Tujuan balasan saya: [jelaskan inti jawaban, mis. minta maaf keterlambatan & infokan estimasi selesai besok jam 10.00].
Format: singkat (maksimal 4 kalimat per opsi), siap kirim tanpa perlu banyak edit."""),
    ("4. Ubah Catatan Berantakan Jadi Laporan Rapi",
     """Bertindaklah sebagai editor dokumen kerja.
Ubah catatan acak berikut menjadi laporan perkembangan mingguan untuk [atasan / kepala lembaga / klien].
Struktur output:
- Ringkasan Eksekutif (2 kalimat)
- Pekerjaan Selesai (poin singkat)
- Sedang Berjalan
- Kendala & Usulan Solusi
Catatan mentah: [tempel catatan]"""),
    ("5. Bikin Materi Ajar / Presentasi Singkat (Khusus Guru & Trainer)",
     """Bertindaklah sebagai pendidik kreatif yang pandai menjelaskan konsep sulit dengan bahasa sederhana.
Buatkan kerangka materi untuk topik "[isi topik]" bagi audiens [tingkat kelas / pemula / karyawan].
Format:
- 1 analogi sehari-hari sebagai pembuka
- 3 poin inti (maksimal 2 kalimat per poin)
- 3 pertanyaan diskusi singkat
- 5 soal latihan pilihan ganda beserta kunci jawabannya."""),
    ("6. Bikin Rumus Excel / Google Sheets Tanpa Pusing",
     """Bertindaklah sebagai ahli Google Sheets & Excel.
Saya punya tabel dengan kolom:
- Kolom A: [mis. Tanggal] | Kolom B: [mis. Nama / Kategori]
- Kolom C: [mis. Status]  | Kolom D: [mis. Nominal]
Saya ingin menghitung: [jelaskan hasil yang diinginkan, mis. total nominal di kolom D khusus yang statusnya "Lunas" di bulan Desember].
Berikan rumus yang siap copy-paste untuk Google Sheets dan jelaskan singkat cara kerjanya."""),
    ("7. Bikin Skrip Google Apps Script (Tanpa Bisa Coding)",
     """Bertindaklah sebagai developer Google Apps Script.
Buatkan skrip Google Apps Script untuk Google Sheets bernama "[nama sheet, mis. Data_Masuk]" dengan kolom: [sebutkan urutan kolom A, B, C, dst.].
Tugas skrip: [mis. kirim email otomatis ke alamat di Kolom C setiap kali Kolom E diubah menjadi "Disetujui", lalu tulis "Terkirim" di Kolom F].
Sertakan panduan pemasangan langkah demi langkah untuk pemula."""),
    ("8. Susun SOP Kerja Sederhana (Biar Bisa Didelegasikan)",
     """Bertindaklah sebagai konsultan operasional untuk tim kecil/UMKM.
Buatkan SOP sederhana untuk pekerjaan: "[isi pekerjaan rutin, mis. Rekap Pesanan Harian / Input Data Pendaftaran Baru]".
Format:
- Tujuan (1 kalimat) & Alat yang dipakai
- Langkah kerja bernomor (maksimal 8 langkah, singkat & jelas)
- Checklist pengecekan akhir sebelum selesai."""),
    ("9. Cek & Perbaiki Bahasa Tulisan Sebelum Dikirim",
     """Bertindaklah sebagai proofreader bahasa Indonesia.
Periksa teks di bawah ini dari typo, kalimat berbelit, dan nada yang kurang pas untuk [email resmi / pengumuman grup WA / proposal].
Berikan:
1. Versi revisi yang lebih jernih dan enak dibaca.
2. Daftar singkat 3 perbaikan utama yang kamu lakukan.
Teks asli: [tempel teks]"""),
    ("10. Ide Konten & Promosi 7 Hari untuk UMKM / Personal Brand",
     """Bertindaklah sebagai content strategist media sosial.
Bidang saya: [isi bidang usaha/keahlian]. Target audiens: [siapa pembelinya].
Buatkan rencana 7 ide konten (rasio 5 edukasi/bantu : 2 promosi lembut) dalam bentuk tabel berisi:
Hari | Hook Pembuka (3 detik) | Poin Isi | CTA (Ajakan).
Gaya bahasa: santai, membumi, dan langsung relevan dengan masalah harian audiens."""),
]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


prompt_cards_html = "\n".join(
    f"""
    <div class="pcard">
      <div class="ptitle">{esc(title)}</div>
      <pre class="pcode">{esc(body)}</pre>
    </div>
    """
    for title, body in PROMPTS
)

PDF_HTML = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8" />
<style>
  @page {{ size: A4; margin: 16mm 15mm 16mm 15mm; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    color: #0f172a; background: #ffffff; font-size: 11pt; line-height: 1.5;
  }}
  .hero {{
    background: linear-gradient(135deg, #0b132b 0%, #172554 100%);
    color: #f8fafc; padding: 24px 26px; border-radius: 14px; margin-bottom: 18px;
  }}
  .hero .badge {{
    display: inline-block; background: rgba(16,185,129,0.22); color: #6ee7b7;
    padding: 4px 12px; border-radius: 999px; font-size: 8.5pt; font-weight: 800;
    letter-spacing: 0.8px; text-transform: uppercase; margin-bottom: 10px;
  }}
  .hero h1 {{ font-size: 20pt; line-height: 1.2; font-weight: 900; margin-bottom: 8px; }}
  .hero p {{ font-size: 10pt; color: #cbd5e1; }}
  .hero .meta {{ margin-top: 12px; font-size: 9pt; color: #93c5fd; font-weight: 600; }}

  .tip-box {{
    background: #eff6ff; border-left: 4px solid #2563eb; border-radius: 8px;
    padding: 12px 14px; margin-bottom: 18px; font-size: 9.8pt; color: #1e3a8a;
  }}
  h2 {{
    font-size: 13.5pt; font-weight: 800; color: #0f172a;
    border-bottom: 2px solid #e2e8f0; padding-bottom: 6px; margin: 18px 0 12px 0;
  }}
  .pcard {{
    border: 1px solid #cbd5e1; border-radius: 10px; padding: 12px 14px;
    margin-bottom: 11px; background: #ffffff; break-inside: avoid; page-break-inside: avoid;
  }}
  .ptitle {{
    font-size: 10.5pt; font-weight: 800; color: #0369a1; margin-bottom: 6px;
  }}
  .pcode {{
    white-space: pre-wrap; word-wrap: break-word;
    font-family: Consolas, 'Courier New', monospace; font-size: 8.8pt; line-height: 1.45;
    background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px;
    padding: 9px 11px; color: #1e293b;
  }}
  table {{
    width: 100%; border-collapse: collapse; margin: 10px 0 14px 0; font-size: 9.5pt;
    break-inside: avoid; page-break-inside: avoid;
  }}
  th, td {{ border: 1px solid #cbd5e1; padding: 7px 10px; text-align: left; }}
  th {{ background: #f1f5f9; font-weight: 800; color: #0f172a; }}
  .formula-list {{
    background: #f0fdf4; border: 1px solid #86efac; border-radius: 10px;
    padding: 12px 14px; margin-bottom: 14px; font-size: 9.5pt;
    break-inside: avoid; page-break-inside: avoid;
  }}
  .formula-list li {{ margin-left: 18px; margin-bottom: 5px; }}
  code {{
    font-family: Consolas, monospace; background: #e2e8f0; padding: 1px 5px; border-radius: 4px; font-size: 8.8pt;
  }}
  .footer-cta {{
    margin-top: 20px; background: #0f172a; color: #f8fafc; border-radius: 12px;
    padding: 16px 20px; break-inside: avoid; page-break-inside: avoid;
  }}
  .footer-cta h3 {{ font-size: 11.5pt; color: #38bdf8; margin-bottom: 6px; }}
  .footer-cta p {{ font-size: 9.5pt; color: #cbd5e1; }}
  .footer-cta a {{ color: #6ee7b7; font-weight: 700; text-decoration: none; }}
</style>
</head>
<body>
  <div class="hero">
    <div class="badge">Paket Gratis • Edisi Produktivitas AI</div>
    <h1>10 Prompt AI Siap Pakai + Template Google Sheets Harian</h1>
    <p>Panduan praktis untuk Admin/Staf, Guru/Pendidik, dan Pemilik UMKM agar kerja lebih rapi, cepat, dan hemat waktu.</p>
    <div class="meta">Disusun oleh Ahmad Syarifuddin Rizqi • Instagram &amp; Threads: @elekngganteng • Portofolio: rizqiopel.my.id</div>
  </div>

  <div class="tip-box">
    <strong>Cara Pakai Cepat:</strong> Pilih prompt di bawah, <strong>copy</strong> teksnya, ganti bagian di dalam tanda <code>[kurung siku]</code> sesuai kebutuhanmu, lalu tempel di <strong>Gemini, ChatGPT, atau Claude</strong>. Ingat prinsip aman: selalu samarkan NIK, password, atau data sensitif asli sebelum dikirim ke AI.
  </div>

  <h2>Bagian 1 — 10 Prompt AI Siap Pakai (Rumus P-T-F)</h2>
  {prompt_cards_html}

  <h2>Bagian 2 — Struktur Template Google Sheets “Rekap Kerja &amp; Tugas Harian”</h2>
  <p style="font-size:9.8pt;color:#334155;margin-bottom:8px;">Buat 1 file Google Sheets baru dengan 2 tab (<code>Tugas_Harian</code> dan <code>Ringkasan</code>) agar semua pekerjaan terkumpul rapi dalam satu tempat:</p>
  <table>
    <thead>
      <tr><th>Kolom</th><th>Header</th><th>Contoh Isi / Dropdown Validasi</th></tr>
    </thead>
    <tbody>
      <tr><td>A</td><td><strong>Tanggal</strong></td><td>2026-12-22</td></tr>
      <tr><td>B</td><td><strong>Kategori</strong></td><td>Dropdown: Admin, Konten, Klien, Rutin</td></tr>
      <tr><td>C</td><td><strong>Nama Tugas</strong></td><td>Rekap laporan bulanan</td></tr>
      <tr><td>D</td><td><strong>Prioritas</strong></td><td>Dropdown: Tinggi, Sedang, Rendah</td></tr>
      <tr><td>E</td><td><strong>Status</strong></td><td>Dropdown: Belum, Proses, Selesai</td></tr>
      <tr><td>F</td><td><strong>Deadline</strong></td><td>2026-12-24</td></tr>
      <tr><td>G</td><td><strong>Catatan / Link File</strong></td><td>Link Google Drive / Docs terkait</td></tr>
      <tr><td>H</td><td><strong>Waktu Selesai</strong></td><td>Terisi otomatis oleh bonus Apps Script di bawah</td></tr>
    </tbody>
  </table>

  <div class="formula-list">
    <strong>Rumus Otomatis di Tab <code>Ringkasan</code>:</strong>
    <ul>
      <li><strong>Total Tugas:</strong> <code>=COUNTA(Tugas_Harian!C2:C)</code></li>
      <li><strong>Sudah Selesai:</strong> <code>=COUNTIF(Tugas_Harian!E2:E, "Selesai")</code></li>
      <li><strong>Masih Proses/Belum:</strong> <code>=COUNTIF(Tugas_Harian!E2:E, "&lt;&gt;Selesai")</code></li>
      <li><strong>Persentase Selesai:</strong> <code>=IFERROR(COUNTIF(Tugas_Harian!E2:E,"Selesai")/COUNTA(Tugas_Harian!C2:C), 0)</code> <em>(format sebagai %)</em></li>
    </ul>
  </div>

  <h2>Bagian 3 — Bonus Skrip Google Apps Script (Auto-Timestamp)</h2>
  <div class="pcard">
    <div class="ptitle">Cara Pasang: Klik Extensions → Apps Script → tempel kode di bawah → Save</div>
    <pre class="pcode">function onEdit(e) {{
  const sheet = e.source.getActiveSheet();
  if (sheet.getName() !== 'Tugas_Harian') return;

  const row = e.range.getRow();
  const col = e.range.getColumn();

  // Jika Kolom E (5) diubah menjadi "Selesai", catat tanggal &amp; jam otomatis di Kolom H (8)
  if (row > 1 &amp;&amp; col === 5 &amp;&amp; e.value === 'Selesai') {{
    sheet.getRange(row, 8).setValue(new Date());
  }}
}}</pre>
  </div>

  <div class="footer-cta">
    <h3>Butuh Sistem Web, Dashboard, atau Otomasi Kerja Khusus?</h3>
    <p>Saya membantu UMKM, lembaga pendidikan, dan tim kecil merapikan alur kerja lewat Google Apps Script, integrasi AI, dan aplikasi web custom. Lihat portofolio &amp; kontak di <a href="https://rizqiopel.my.id">rizqiopel.my.id</a> atau follow <strong>@elekngganteng</strong> di Instagram &amp; Threads.</p>
  </div>
</body>
</html>
"""

hero_html_path = HTML_DIR / "lynk_hero.html"
pdf_html_path = HTML_DIR / "paket_gratis_pdf.html"
hero_png_path = BASE / "lynk_hero_paket_gratis.png"
pdf_out_path = BASE / "Paket_Gratis_10_Prompt_AI_dan_Google_Sheets.pdf"

hero_html_path.write_text(HERO_HTML, encoding="utf-8")
pdf_html_path.write_text(PDF_HTML, encoding="utf-8")

# Render Hero PNG (1200x675)
subprocess.run(
    [
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--window-size=1200,675", "--force-device-scale-factor=1",
        f"--screenshot={str(hero_png_path)}", hero_html_path.as_uri(),
    ],
    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)

# Render PDF (A4)
subprocess.run(
    [
        CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
        f"--print-to-pdf={str(pdf_out_path)}", pdf_html_path.as_uri(),
    ],
    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)

print(f"HERO_OK: {hero_png_path} ({hero_png_path.stat().st_size} bytes)")
print(f"PDF_OK:  {pdf_out_path} ({pdf_out_path.stat().st_size} bytes)")
