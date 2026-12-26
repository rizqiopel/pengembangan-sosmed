# Rencana Pengembangan Sosial Media: `@elekngganteng` & LinkedIn Ahmad Syarifuddin

**Akun Target (Terhubung via Repliz):**
1. **Instagram** — Elek Tur Ngganteng (`@elekngganteng` | ID: `69c2bd275f0c5e58b4988bce`)
2. **Threads** — Elek Tur Ngganteng (`@elekngganteng` | ID: `69b442dacb039db7d7d9cb47`)
3. **LinkedIn** — Ahmad Syarifuddin (`ahmad-syarifuddin-rizqi` | ID: `6b214b6dbef403667570f821`)

> **Catatan Batasan:** Konten **MADRA** dikelola secara terpisah di luar rencana ini, namun **masuk dalam perhitungan kuota tayang harian** agar akun tidak kebanjiran posting di hari yang sama. Jangan membuat draf atau mengubah jadwal MADRA; selalu cek `GET /public/schedule` agar slot baru mengisi sela di luar jam tayang MADRA.

---

## 0. SOP WAJIB PRA-BATCH: Riset & Evaluasi Konten Tayang

> **Aturan Emas:** **Dilarang langsung menulis draf atau menyusun rencana batch baru sebelum menjalankan 5 langkah Riset & Evaluasi di bawah ini.** Ringkasan temuan evaluasi wajib ditulis di bagian paling atas setiap file `draf_konten_batch_*.md`.

### Langkah 1 — Tarik Data Performa & Antrean Repliz (`konten/evaluasi_repliz.ps1`)
Jalankan skrip diagnostik read-only (`powershell -ExecutionPolicy Bypass -File .\konten\evaluasi_repliz.ps1`) untuk menarik:
1. **Metrik Harian Akun (`GET /public/account/{id}/statistic`):**
   - **Instagram:** tren harian `reach`, total `views`, `saves`, `shares`, `likes`, `profileLinksTaps`, `followersCount`.
   - **Threads:** tren harian `views.graphs`, `replies`, `likes`, `reposts`, `followersCount`, serta `clicks` per URL di profil.
   - *(Catatan teknis: endpoint statistik belum tersedia untuk LinkedIn [404] dan statistik per-item konten mengembalikan [402] pada paket saat ini — atribusi dilakukan dengan mencocokkan lonjakan tanggal grafik harian terhadap kalender `scheduleAt` + catatan insight manual bila ada).*
2. **Suara & Pertanyaan Audiens (`GET /public/comment?page=1&limit=50`):**
   - Identifikasi post mana yang memicu diskusi terpanjang, keberatan/keraguan audiens, serta komentar berstatus `pending` yang perlu segera dibalas.
3. **Peta Slot Kosong & Jadwal MADRA (`GET /public/schedule`):**
   - Cek semua post `pending` untuk 3–7 hari ke depan agar perhitungan kuota harian (**IG 3x, Threads 3x, LinkedIn 1x termasuk MADRA**) presisi dan bebas bentrok jam.

### Langkah 2 — Klasifikasi Konten Tayang (Stasiun 7 *Pabrik Cuan*)
Kelompokkan konten dari batch sebelumnya ke dalam 3 kategori:
- **Pemenang (Top 20–30%):** Lonjakan reach/views signifikan di atas rata-rata harian atau memicu banyak balasan/save → **wajib diduplikasi minimal 1–2 variasi** di batch berikutnya (pertahankan topik/sudut konflik inti, ganti format atau hook).
- **Stabil:** Performa sesuai baseline → lanjutkan secukupnya untuk menjaga variasi pilar.
- **Sepi (Bottom 30%):** Jangan dihapus; diagnosis apakah masalahnya di **hook 3 detik / judul Slide 1 terlalu datar** atau **pertanyaan terlalu umum**, lalu uji ulang topiknya dengan hook peringatan/kontras.

### Langkah 3 — Tambang Ide dari Komentar & Tren Terbaru
- Ambil **minimal 1–2 pertanyaan, perdebatan, atau istilah nyata** dari kolom komentar audiens (contoh: perdebatan *Excel vs Google Sheets* atau ketakutan *belum bisa coding Apps Script*).
- Lakukan **riset tren singkat** sesuai konteks kalender kerja audiens (guru: awal/akhir semester, modul ajar, NotebookLM; admin/staf & UMKM: tutup/buka bulan, rekap laporan, fitur baru Gemini/Workspace).

### Langkah 4 — Kunci Sudut & Rasio 4:1 Batch Berikutnya
- Terjemahkan hasil evaluasi + riset menjadi daftar topik **Batch 3-Hari** dengan tetap menjaga rasio **4 konten bantu : 1 konten arah cuan (Pintu Gudang)** sebelum menulis naskah lengkap.

### Langkah 5 — Tulis Laporan Evaluasi di Kepala Dokumen Draf
- Setiap dokumen draf batch wajib dibuka dengan blok **"Ringkasan Riset & Evaluasi Pra-Batch"** (angka kunci, konten pemenang, insight komentar, dan keputusan strategi batch tersebut).

---

## 1. Peran & Positioning Tiap Akun

Pisahkan **jalur konten & gaya bahasa** sesuai karakter audiens masing-masing platform (jangan copy-paste mentah):

| Platform | Peran Utama | Karakter & Gaya Bahasa | Jalur Cuan Utama (dari E-book) |
|---|---|---|---|
| **Instagram** (`@elekngganteng`) | **Mesin Jangkauan (Discovery) & Konversi** | Santai, *relatable*, hook kontras, visual praktis | Produk Digital (Lynk.id), Lead Magnet komen kata kunci (`"MAU"`), Affiliate, Endorse |
| **Threads** (`@elekngganteng`) | **Mesin Interaksi Harian & Validasi Ide** | Obrolan santai, *unpopular opinion*, pemicu diskusi | Trafik ke IG/Link Bio, validasi topik pemenang sebelum diangkat jadi Reels/Carousel |
| **LinkedIn** (`Ahmad Syarifuddin`) | **Otoritas Profesional & Jejaring** | Jernih, profesional, reflektif, berbasis studi kasus | Jasa/freelance/konsultasi (`rizqiopel.my.id`), produk digital B2B, kolaborasi/workshop |

---

## 2. Niche Terkunci (Skor Niche 25 = **25/25** — Basis E-book Niche #11)

### A. Instagram & Threads (`@elekngganteng`)
- **Niche Utama:** **AI Praktis, Tools Gratis & Otomasi Kerja Harian**
- **Rumus Sub-Niche:**
  > *Tips AI (Gemini/ChatGPT/Claude/NotebookLM), Google Sheets/Apps Script & tools kerja gratis + untuk pemula, guru, admin/staf & UMKM + sudut unik: dijelaskan dengan bahasa santai, langsung praktik, tanpa istilah teknis ribet (dari praktisi AI Builder & Gemini Certified Educator).*
- **Saran Bio:**
  > AI Builder & Gemini Certified Educator 🛠️  
  > Bantu pemula, guru & admin kerja lebih cepat pakai AI & Google Sheets  
  > 👇 Ambil Template & Prompt Gratis
- **Jalur Cuan:** Lead magnet gratis via komen `"MAU"`, produk digital murah di Lynk.id (*Paket Prompt Guru/Admin*, *Template Otomasi Google Sheets*), affiliate tools/AI.

### B. LinkedIn (`Ahmad Syarifuddin`)
- **Niche Utama:** **Web Development, Workflow Automation & AI Implementation**
- **Rumus Sub-Niche:**
  > *Otomasi alur kerja (Apps Script, Web App, AI Agent) + untuk pemilik UMKM, pengelola lembaga/instansi & profesional + sudut unik: studi kasus nyata, solusi hemat biaya, & praktik AI yang aman.*
- **Saran Headline/Bio:**
  > Web Developer & AI Builder | Gemini Certified Educator | Bantu bisnis & lembaga otomatisasi alur kerja pakai Web App, Google Apps Script & AI | rizqiopel.my.id
- **Jalur Cuan:** Inbound lead jasa web, dashboard, workflow automation & integrasi AI (`rizqiopel.my.id`), serta kolaborasi/workshop.

---

## 3. Pilar Konten (Rumus 4:1 dari *Pabrik Cuan*)

Terapkan rasio **4 konten bantu : 1 konten arah cuan** di setiap siklus batch:

1. **40% — Edukasi & Solusi Praktis (Tarik Save & Share)**
   - 1 masalah spesifik → 1 solusi langsung bisa dipraktikkan hari ini.
   - Struktur wajib: **Hook 3 detik / judul Slide 1 yang tajam → Isi 1 poin berguna → CTA komen/simpan**.
2. **30% — Pengalaman Nyata, Opini Tajam & Relatable (Bangun Trust & Diskusi)**
   - Sudut pandang praktisi (*unpopular opinion*, perbandingan *before vs after*, kesalahan umum yang sering kejadian di kantor/sekolah).
3. **20% — Interaksi & Validasi (Tambang Ide dari Audiens)**
   - Pertanyaan spesifik berpilihan / adu pengalaman di Threads, atau menjawab langsung komentar menarik dari post sebelumnya.
4. **10%–20% — Pintu Gudang (Monetisasi Lembut)**
   - Alur sederhana: **Konten bermanfaat → CTA komen kata kunci (`"MAU"`, `"GEMINI"`, `"SHEETS"`, dll.) → kirim link via DM → akses lead magnet / checkout Lynk.id / `rizqiopel.my.id`**.

---

## 4. Ritme Harian & Siklus Perencanaan Batch 3-Hari

### A. Kuota Tayang Harian (Senin – Sabtu, **Sudah Termasuk MADRA**)
| Platform | Target Total / Hari (Sen–Sab) | Jika Hari **ADA MADRA** *(MADRA: 2 IG, 1 Threads, 1 LinkedIn pagi)* | Jika Hari **TANPA MADRA** | Hari **Minggu** |
|---|---|---|---|---|
| **Instagram** (`@elekngganteng`) | **3 post / hari** | **+1 post baru** (`19:00 WIB` — utamakan **Reels** untuk jangkauan) | **+3 post baru** (`08:00` Single Card • `13:30` Carousel • `19:00` Reels) | **Kosong (0 post baru)** |
| **Threads** (`@elekngganteng`) | **3 post / hari** | **+2 post baru** (`13:00` & `20:00 WIB`) | **+3 post baru** (`08:00`, `13:00`, & `20:00 WIB`) | **Kosong (0 post baru)** |
| **LinkedIn** (`Ahmad Syarifuddin`) | **1 post / hari** | **0 post baru** *(kuota 1/hari sudah terisi MADRA `09:00`)* | **+1 post baru** (`08:00 WIB`) | **Kosong (0 post baru)** |
| **Total Produksi Baru** | *(7 tayang aktif/hari)* | **3 konten baru / hari** | **7 konten baru / hari** | **Evaluasi & Riset** |

> **Catatan Variasi Format Instagram (Anti-Jenuh & Cepat Dirender):**
> - **Pagi (`08:00 WIB` — Hari Tanpa MADRA):** *Single Card / Cheat-Sheet 1 Slide (1080×1350)* — tabel ringkas, contekan rumus, atau perbandingan cepat yang memancing *Save*.
> - **Siang (`13:30 WIB` — Hari Tanpa MADRA):** *Carousel Edukasi (5–6 Slide, 1080×1350)* — panduan langkah demi langkah.
> - **Malam (`19:00 WIB` — Setiap Senin–Sabtu):** *Reels (30–45 detik, 1080×1920)* — penggerak utama reach non-follower (gunakan hook peringatan *"Stop/Jangan..."* atau *Before vs After*).

### B. Siklus Kerja Per 3 Hari + Minggu Evaluasi
1. **Hari Minggu (0 Post Baru — Hari Riset, Evaluasi & Perencanaan):**
   - Jalankan **SOP Pra-Batch (Bagian 0)** untuk mengevaluasi seluruh konten pekan berjalan.
   - Balas komentar `pending` yang belum terjawab & rapikan link/aset Pintu Gudang.
   - Susun, render aset, dan jadwalkan **Batch A (3 Hari: Senin – Selasa – Rabu)**.
2. **Hari Rabu Sore/Malam (Checkpoint Tengah Pekan):**
   - Jalankan **SOP Pra-Batch (Bagian 0)** secara ringkas atas performa Senin–Rabu + cek jadwal MADRA Kamis–Sabtu.
   - Susun, render aset, dan jadwalkan **Batch B (3 Hari: Kamis – Jumat – Sabtu)**.

---

## 5. Roadmap 30 Hari (4 Minggu — Disesuaikan Siklus Batch 3-Hari)

### Minggu 1 (22–28 Des 2026) — Fondasi, Validasi Awal & Lead Magnet Pertama
- Kunci sub-niche 3 akun, luncurkan 15 konten pertama + siapkan Paket Gratis (*10 Prompt P-T-F + Template Sheets*).
- Evaluasi sinyal perdana (terbukti: *Google Sheets + Apps Script* viral `3.073 views` di Threads; *Reels Keamanan Data AI* tembus `106 reach` di IG).

### Minggu 2 (29 Des 2026 – 3 Jan 2027) — Akselerasi Volume 3x/Hari & Duplikasi Pemenang
- Mulai ritme baru **IG 3x/hari + Threads 3x/hari + LinkedIn 1x/hari (termasuk MADRA)** dalam 2 batch 3-hari (Batch Sen–Rab & Batch Kam–Sab).
- Duplikasi topik pemenang (*Sheets + Apps Script tanpa coding*, *Excel vs Sheets*, *Reels hook peringatan/praktis*, dan momentum *siap kerja rapi 2027*).
- Balas seluruh komentar organik yang masuk dalam <24 jam untuk mengunci komunitas awal.

### Minggu 3 (5–10 Jan 2027) — Transisi Pasca-MADRA Season 1 & Pintu Gudang Lynk.id
- Catatan penting: **MADRA Season 01 berakhir di EP 12 pada Kamis, 7 Jan 2027**. Mulai Jumat, 8 Jan 2027 (jika belum ada Season 02), seluruh slot harian diisi penuh oleh konten non-MADRA (7 konten baru/hari Senin–Sabtu).
- Aktifkan katalog **Lynk.id** berisi 1 Lead Magnet Gratis + 1 Produk Digital Murah perdana, uji alur **Komen Kata Kunci → DM Link → Download/Checkout** 2x dalam seminggu.

### Minggu 4 (12–17 Jan 2027) — Optimasi Konversi & Skala Konten Pemenang
- Evaluasi 4 minggu penuh di hari Minggu: gandakan 5 topik dengan *reach + save + diskusi + klik link* tertinggi menjadi seri rutin.
- Pangkas sudut/format yang konsisten di bawah baseline setelah 2x uji perbaikan hook.

---

## 6. KPI Evaluasi (Dicek Tiap Rabu & Minggu lewat SOP Pra-Batch)

| Metrik | Target Siklus Baru | Tindakan Jika Rendah |
|---|---|---|
| **Kepatuhan Kuota Harian (Sen–Sab)** | IG 3/hari, Threads 3/hari, LinkedIn 1/hari *(termasuk MADRA)* | Kunci produksi per Batch 3-Hari tiap Minggu & Rabu |
| **Reach Harian IG (`account/statistic`)** | Rata-rata >40–100+ reach/hari; Save rutin bertambah | Gunakan hook *"Stop/Jangan..."* atau *Before/After* di detik/slide ke-1 |
| **Views & Diskusi Threads** | >300–1.000+ views/hari & minimal 5–15 balasan/batch | Angkat sudut *unpopular opinion* / adu kebiasaan kerja nyata & balas semua komen |
| **Otoritas LinkedIn** | Konsisten 1 post berkualitas/hari tanpa tabrakan jam | Fokus studi kasus penghematan waktu/biaya & ajakan diskusi di penutup |
| **Komen Kata Kunci (`"MAU"` / klik link)** | Muncul rutin di tiap konten Pintu Gudang | Tunjukkan preview visual isi template/prompt & permudah 1-klik di bio/DM |

---

## 7. Guardrails (Zona Merah dari E-book)
- Hindari klaim kesehatan/obat, janji kaya instan/investasi/pinjol, judi, reupload konten orang lain tanpa izin, dan isu SARA/politik panas.
- Jangan melebih-lebihkan klaim AI (selalu tekankan verifikasi manusia & keamanan data sensitif agar trust jangka panjang terjaga).
