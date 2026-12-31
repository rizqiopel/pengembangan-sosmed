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

THREADS_ID = "69b442dacb039db7d7d9cb47"
LINKEDIN_ID = "6b214b6dbef403667570f821"

POSTS = [
    # --- LINKEDIN (2) ---
    {
        "label": "B2-L1 - LinkedIn Kam 31 Des 12:00 WIB",
        "body": {
            "title": "",
            "description": """Dari sekian banyak diskusi seputar AI dan produktivitas selama akhir 2026, ada dua kalimat dari kolom komentar minggu ini yang paling mengena:

1. "Masalahnya bukan kurang tools, tapi belum ada alur kerjanya."
2. "Yang sering hilang justru jembatan antara AI chat dan spreadsheet — format output yang langsung bisa masuk tabel."

Sebagai seseorang yang membangun sistem web dan workflow automation untuk kebutuhan nyata, dua poin ini merangkum akar masalah sebagian besar inisiatif digitalisasi yang macet di tengah jalan.

Menjelang 2027, ini 3 pelajaran arsitektur sederhana yang layak dipegang sebelum tim Anda menambah langganan software atau AI baru:

1. Alur kerja dulu, baru tools
Jika input, penanggung jawab, dan format output belum disepakati dalam satu alur sederhana, teknologi secanggih apa pun hanya mempercepat kekacauan operasional.

2. Perlakukan AI sebagai penghasil struktur, bukan sekadar penulis teks
Nilai terbesar AI di administrasi bukan menghasilkan paragraf panjang yang enak dibaca — melainkan mengubah input berantakan menjadi output terstruktur (tabel, JSON, CSV, rumus) yang langsung bisa diproses sistem data.

3. Satu sumber kebenaran mengalahkan 12 file terpisah
Memisahkan laporan ke belasan file bulanan membuat evaluasi tahunan berubah menjadi proyek copy-paste manual. Satu struktur master dengan tampilan ringkasan dinamis jauh lebih tahan berkembang.

Menutup 2026, satu hambatan alur kerja apa yang paling ingin Anda rapikan di tim atau lembaga Anda pada awal 2027?

#WorkflowAutomation #AIImplementation #DigitalTransformation #Productivity #SystemDesign""",
            "type": "text",
            "medias": [],
            "accountId": LINKEDIN_ID,
            "scheduleAt": "2026-12-31T12:00:00+07:00",
        },
    },
    {
        "label": "B2-L2 - LinkedIn Sab 2 Jan 08:00 WIB",
        "body": {
            "title": "",
            "description": """Memasuki awal tahun 2027, pertanyaan yang paling sering saya temui dari pemilik UMKM dan pengelola lembaga adalah:

"Kapan kami cukup pakai Google Sheets + Apps Script + AI, dan kapan sudah waktunya membangun aplikasi web custom?"

Banyak organisasi salah langkah di dua ekstrem: memaksa spreadsheet menanggung proses bisnis yang sudah terlalu kompleks, atau sebaliknya — langsung menghabiskan anggaran besar untuk software custom padahal kebutuhan hariannya masih sangat sederhana.

Ini kerangka keputusan objektif yang biasa saya gunakan sebelum merancang solusi:

Cukup mulai dari Google Sheets + Apps Script + AI jika:
- Jumlah pengguna aktif masih di bawah 10–15 orang dan kolaborasi cukup berbasis Google Workspace.
- Alur utamanya berupa pencatatan, rekap bulanan, form masuk, notifikasi email, dan ekspor dokumen PDF.
- Anda ingin validasi proses kerja cepat dengan biaya infrastruktur hampir nol.

Sudah waktunya naik ke Web App custom (misalnya Laravel / React + integrasi API AI) jika:
- Data sudah puluhan hingga ratusan ribu baris sehingga spreadsheet mulai lambat atau rawan terhapus tak sengaja.
- Dibutuhkan hak akses berlapis (role-based access), jejak audit ketat, atau integrasi lintas sistem (pembayaran, ERP, WhatsApp API resmi, CBT).
- Privasi dan tata kelola data lembaga/klien mewajibkan kontrol penuh atas database dan siapa yang boleh mengaksesnya.

Kabar baiknya: jika struktur tabel master sejak di spreadsheet sudah rapi, transisi ke aplikasi web custom jauh lebih cepat dan minim risiko.

Bagi Anda yang sedang merencanakan efisiensi operasional atau migrasi sistem di Q1 2027 — beberapa studi kasus pemetaan alur kerja, otomasi Apps Script, dan pengembangan web app yang pernah saya kerjakan tersedia di rizqiopel.my.id.

Di posisi saat ini, sistem di tim Anda lebih butuh perapian alur dasar dulu atau sudah masuk tahap bangun aplikasi custom?

#WebDevelopment #GoogleAppsScript #WorkflowAutomation #AIBuilder #UMKMIndonesia""",
            "type": "text",
            "medias": [],
            "accountId": LINKEDIN_ID,
            "scheduleAt": "2027-01-02T08:00:00+07:00",
        },
    },
    # --- THREADS (8) ---
    {
        "label": "B2-T1 - Threads Kam 31 Des 12:00 WIB",
        "body": {
            "title": "",
            "description": """Kemarin ada komentar keren banget di post soal AI + Google Sheets:
"Yang sering hilang justru jembatan antara keduanya — format output yang langsung bisa masuk tabel."

Valid banget. Biar nggak capek rapihin hasil AI baris per baris, selalu selipkan kalimat ini di akhir prompt:
"Tampilkan dalam format tabel tanpa teks pembuka atau penutup." (Atau di Gemini tinggal klik tombol Export to Sheets).

Kamu biasanya pakai cara apa biar hasil AI langsung rapi pas ditempel ke Sheets/Excel?""",
            "type": "text",
            "medias": [],
            "accountId": THREADS_ID,
            "scheduleAt": "2026-12-31T12:00:00+07:00",
        },
    },
    {
        "label": "B2-T2 - Threads Kam 31 Des 16:00 WIB",
        "body": {
            "title": "",
            "description": """Unpopular opinion tutup tahun 2026:

Kerjaan kamu lama itu jarang banget karena kurang tools AI. Kebanyakan justru karena alur kerjanya sendiri belum jelas.

Kalau proses manualnya masih bolak-balik dan file-nya tersebar di 5 folder, dikasih AI secanggih apa pun cuma bikin kekacauannya lebih cepat.

Menurutmu, yang paling bikin kerjaan keteteran tahun ini: kurang tools, atau alur yang belum rapi?""",
            "type": "text",
            "medias": [],
            "accountId": THREADS_ID,
            "scheduleAt": "2026-12-31T16:00:00+07:00",
        },
    },
    {
        "label": "B2-T3 - Threads Kam 31 Des 20:00 WIB",
        "body": {
            "title": "",
            "description": """Malam tahun baru nggak usah bikin resolusi kerja yang muluk-muluk dulu.

Kadang yang paling kerasa efeknya di 2027 justru hal receh:
- Folder file kerja nggak penuh "Revisi_Final_Fix2"
- Semua rekap masuk 1 Tab Master (nggak bikin 12 file terpisah)
- Berhenti lembur cuma gara-gara copy-paste manual

Resolusi kerja "receh" apa yang paling pengen kamu beresin mulai awal Januari nanti?""",
            "type": "text",
            "medias": [],
            "accountId": THREADS_ID,
            "scheduleAt": "2026-12-31T20:00:00+07:00",
        },
    },
    {
        "label": "B2-T4 - Threads Jum 1 Jan 13:00 WIB",
        "body": {
            "title": "",
            "description": """Trik 1 menit buat kamu yang tahun ini masih sering pusing nulis rumus Google Sheets atau Excel:

Stop hafalin sintaks QUERY, SUMIFS, atau XLOOKUP dari nol.

Cukup tulis ke Gemini/ChatGPT posisi kolomnya (misal: "Kolom B = Tanggal, Kolom E = Nominal, saya mau total per bulan di sel C4"). Tinggal tempel rumusnya.

Rumus Sheets/Excel apa yang paling sering bikin kamu nyari-nyari tutorial tiap mau dipakai?""",
            "type": "text",
            "medias": [],
            "accountId": THREADS_ID,
            "scheduleAt": "2027-01-01T13:00:00+07:00",
        },
    },
    {
        "label": "B2-T5 - Threads Jum 1 Jan 20:00 WIB",
        "body": {
            "title": "",
            "description": """Selamat Tahun Baru 2027! Mumpung hari libur sebelum Senin mulai kerja lagi, paket gratis Sistem Rekap 2027 sudah beres dirapikan.

Isinya langsung siap pakai (bukan teori):
- File `Sistem_Rekap_2027.xlsx` (tinggal impor ke Google Sheets: 1 Tab Master + Dashboard otomatis)
- Kode Apps Script siap tempel (jam selesai otomatis + tombol 1-klik Ekspor PDF ke Drive)
- PDF 10 Prompt AI siap pakai

Yang mau file lengkapnya buat modal Senin 4 Januari, komen "MAU" atau "REKAP" di bawah ya 👇""",
            "type": "text",
            "medias": [],
            "accountId": THREADS_ID,
            "scheduleAt": "2027-01-01T20:00:00+07:00",
        },
    },
    {
        "label": "B2-T6 - Threads Sab 2 Jan 08:00 WIB",
        "body": {
            "title": "",
            "description": """Unpopular opinion H-2 masuk kerja & sekolah Senin nanti:

Waktu 15 menit habis cuma buat nyari 1 file itu bukan karena laptop lemot atau memori penuh. Tapi karena pola penamaan file kita sendiri.

Ubah kebiasaan dari `Laporan_Final_Revisi_Fix_Banget.xlsx` jadi `2027-01_Kategori_NamaFile.xlsx`. Diurutkan otomatis berdasarkan bulan, langsung ketemu 3 detik.

Di folder Download/Documents kamu sekarang, masih ada berapa file bernama "Final_Fix"? Jujur aja 😄""",
            "type": "text",
            "medias": [],
            "accountId": THREADS_ID,
            "scheduleAt": "2027-01-02T08:00:00+07:00",
        },
    },
    {
        "label": "B2-T7 - Threads Sab 2 Jan 13:00 WIB",
        "body": {
            "title": "",
            "description": """Kalau besok Minggu mau istirahat total, ini alur 15 menit sore ini biar Senin 4 Januari masuk kerja nggak langsung panik:

1. Lempar PDF proker, silabus, atau target Q1 ke NotebookLM → minta daftar deadline & poin wajibnya
2. Export hasilnya ke 1 Tab Master di Google Sheets sebagai daftar pantau awal tahun
3. Simpan 1 prompt kerja andalan di catatan biar nggak ngetik ulang dari nol

Persiapan awal tahunmu buat Senin nanti sudah beres, atau tim "lihat nanti pas hari H"?""",
            "type": "text",
            "medias": [],
            "accountId": THREADS_ID,
            "scheduleAt": "2027-01-02T13:00:00+07:00",
        },
    },
    {
        "label": "B2-T8 - Threads Sab 2 Jan 20:00 WIB",
        "body": {
            "title": "",
            "description": """Lagi nyusun materi buat minggu pertama kerja 2027 (mulai Senin 4 Jan). Kamu paling butuh dibahas yang mana duluan?

1. Auto-bikin surat / sertifikat / laporan PDF langsung dari Google Sheets
2. Trik bikin output Gemini/ChatGPT rapi masuk tabel tanpa berantakan
3. Alur NotebookLM buat nyusun soal, RPP, atau SOP anti-ngarang

Ketik angka 1, 2, atau 3 di bawah ya — yang paling banyak dipilih saya bikinin panduan lengkapnya 👇""",
            "type": "text",
            "medias": [],
            "accountId": THREADS_ID,
            "scheduleAt": "2027-01-02T20:00:00+07:00",
        },
    },
]


def load_env(path: Path) -> dict:
    if not path.exists():
        raise FileNotFoundError(f"File .env tidak ditemukan di {path}")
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
    parser.add_argument("--execute", action="store_true", help="Kirim POST ke Repliz API")
    args = parser.parse_args()

    if not args.execute:
        for p in POSTS:
            print(f"[DRY-RUN POST] {p['label']} -> {p['body']['scheduleAt']} ({len(p['body']['description'])} chars)")
        print(f"Total: {len(POSTS)} post (dry-run). Tambahkan --execute untuk mengirim ke Repliz.")
        return

    env = load_env(ENV_PATH)
    pair = f"{env['REPLIZ_ACCESS_KEY']}:{env['REPLIZ_SECRET_KEY']}"
    auth = base64.b64encode(pair.encode("utf-8")).decode("ascii")
    ssl_ctx = ssl.create_default_context(cafile=certifi.where())

    for p in POSTS:
        payload = json.dumps(p["body"], ensure_ascii=False).encode("utf-8")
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
                print(f"[OK POST] {p['label']} -> id={data.get('_id')} status={data.get('status')}")
        except urllib.error.HTTPError as err:
            detail = err.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Gagal POST {p['label']}: HTTP {err.code} - {detail}") from err


if __name__ == "__main__":
    main()
