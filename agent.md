# Agent Context — Pengembangan Sosial Media

File ini adalah pegangan konteks cepat agar agen baru yang masuk ke workspace ini langsung paham tujuan proyek, aset, kredensial, daftar akun Repliz, SOP wajib riset & evaluasi pra-batch, strategi aktif, dan aturan kerja.

---

## 1. Ringkasan Proyek
- **Workspace:** `H:\01_Projects\00_pengembangan_sosmed`
- **Tujuan:** Mengembangkan sosial media organik & monetisasi bertahap (lead magnet / produk digital Lynk.id / affiliate / jasa `rizqiopel.my.id`) untuk 3 akun fokus utama menggunakan kerangka dari 2 e-book di workspace dan otomasi penjadwalan + analitik via **Repliz Public API**.
- **Aturan MADRA:** **Jangan membuat draf, mengubah, atau menghapus konten MADRA** karena dikelola terpisah di luar workspace ini. Namun **jadwal MADRA DIHITUNG masuk dalam kuota tayang harian** (`IG 3x/hari + Threads 3x/hari + LinkedIn 1x/hari`), sehingga agen wajib mengecek `GET /public/schedule` lebih dulu untuk menghitung sisa slot harian yang perlu dibuat.
- **Bahasa Komunikasi:** Bahasa Indonesia (sesuai karakter tiap platform).
- **Zona Waktu Target:** WIB (`+07:00`).

---

## 2. Peta File Penting di Workspace
| File | Fungsi |
|---|---|
| `agent.md` | Konteks utama lintas sesi/agen (file ini). |
| `rencana_pengembangan_sosmed.md` | Strategi utama, **SOP Wajib Riset & Evaluasi Pra-Batch**, ritme harian 3-3-1, siklus Batch 3-Hari + Minggu kosong, & KPI. |
| `konten/evaluasi_repliz.ps1` | Skrip diagnostik read-only untuk menarik statistik akun IG/Threads, komentar masuk, dan peta jadwal 7 hari ke depan dari Repliz API sebelum menyusun draf baru. |
| `draf_konten_minggu_1.md` | Arsip kalender & naskah Minggu 1 (22–28 Des 2026 — 15 konten terjadwal). |
| `draf_konten_batch_28_30_des.md` | Laporan evaluasi Minggu 1 + draf 10 konten pelengkap **Batch 3-Hari (Sen 28 – Rab 30 Des 2026)**. |
| `konten/minggu_1/` | Aset visual Carousel PNG, proyek Reels motlab + VO, PDF/banner lead magnet *Paket Gratis 10 Prompt + Sheets*, & skrip penjadwalan Repliz. |
| `pabrik_cuan_dari_konten_creator_senja.md` | Referensi e-book 1: sistem 7 Stasiun, rumus 4:1 (bantu vs jual), struktur Hook–Isi–Ajakan, alur komen `"MAU"` → DM → checkout. |
| `peta_niche_cuan_creator_senja.md` | Referensi e-book 2: Skor Niche 25, 15 niche faceless, rumus sub-niche, tangga cuan, dan zona merah. |
| `.env` | Kredensial Repliz Public API (`REPLIZ_ACCESS_KEY`, `REPLIZ_SECRET_KEY`). **Rahasia — sudah masuk `.gitignore`.** |

---

## 3. Integrasi Repliz Public API (Jadwal, Komentar & Analitik)
Workspace ini terhubung langsung ke **Repliz Public API** menggunakan kredensial di `.env`.

- **Base URL:** `https://api.repliz.com/public`
- **Dokumentasi Resmi:** `https://docs.repliz.com/`
- **Autentikasi:** HTTP Basic Auth (`REPLIZ_ACCESS_KEY` sebagai username, `REPLIZ_SECRET_KEY` sebagai password).
- **Endpoint Penjadwalan:**
  - `GET /public/account?page=1&limit=20` — Daftar akun sosial media terhubung.
  - `GET /public/schedule?page=1&limit=40` — Daftar jadwal posting (`status`: `success` / `pending` / `failed`, termasuk `postId` & `postUrl` untuk post yang sudah tayang).
  - `POST /public/schedule` — Buat jadwal posting baru.
  - `GET /public/schedule/{id}` / `PUT /public/schedule/{id}` / `DELETE /public/schedule/{id}` — Detail, ubah/geser jam, atau hapus jadwal.
- **Endpoint Evaluasi & Riset Audiens (Wajib Dipakai Pra-Batch):**
  - `GET /public/account/{accountId}/statistic` — Statistik akun & grafik harian (**berfungsi penuh untuk IG & Threads**; mengembalikan `404` untuk LinkedIn).
    - *Instagram:* grafik `metrics[].reach` harian, `views`, `saves`, `shares`, `likes`, `totalInteractions`, `followersCount`.
    - *Threads:* grafik `views.graphs[]` harian, `views.total`, `likes`, `replies`, `reposts`, `followersCount`, dan `clicks.urls[]` (jumlah klik per link).
  - `GET /public/comment?page=1&limit=50` — Antrean komentar masuk lintas post (`status`: `pending` / `resolved`, teks komentar, penulis, dan post induk). *(Selalu filter keluar akun `genzed.id` saat analisis).*
  - *(Catatan batasan paket saat ini: `GET /public/content/{postId}/statistic` dan `/public/storage/file/init` mengembalikan `402`. Untuk atribusi performa konten, cocokkan grafik harian `account/{id}/statistic` + `comment` terhadap tanggal/jam `scheduleAt`).*
- **Struktur Payload `POST /public/schedule`:**
  ```json
  {
    "title": "",
    "description": "Isi caption / teks post",
    "type": "text | image | video | reel | album | link | story | document",
    "medias": [{ "type": "image", "url": "https://..." }],
    "accountId": "<ACCOUNT_ID>",
    "scheduleAt": "2026-12-29T08:00:00+07:00"
  }
  ```
- **Hosting Media Publik:** Gunakan **URL publik HTTPS GitHub Raw** dari repo proyek ini:
  - **Repo GitHub (Publik):** `https://github.com/rizqiopel/pengembangan-sosmed`
  - **Base URL Raw:** `https://raw.githubusercontent.com/rizqiopel/pengembangan-sosmed/main/`

---

## 4. Profil Pemilik & Daftar Akun Terhubung di Repliz

### Profil Pemilik Akun
- **Nama:** Ahmad Syarifuddin Rizqi (`rizqiopel`) — Tulungagung, Jawa Timur.
- **Portofolio & Layanan:** `https://rizqiopel.my.id/` (Web Developer & AI Builder: Laravel, JS/Vue/React, Google Sheets & Apps Script, workflow automation, integrasi API AI, landing page, dashboard, sistem CBT/administrasi).
- **Kredensial & Komunitas:** Pendidik Tersertifikasi Gemini (*Gemini Certified Educator*) & penggerak **AI Club Tulungagung** (`aiclub.id/jawa-timur/kab-tulungagung`).

### Fokus Pengembangan Utama
| Platform | Nama | Username | `accountId` | Niche Terkunci |
|---|---|---|---|---|
| **LinkedIn** | Ahmad Syarifuddin | `ahmad-syarifuddin-rizqi` | `6b214b6dbef403667570f821` | **Web Development, Workflow Automation & AI Implementation** (studi kasus, arsitektur hemat biaya, AI aman → inbound lead ke `rizqiopel.my.id`) |
| **Instagram** | Elek Tur Ngganteng | `@elekngganteng` | `69c2bd275f0c5e58b4988bce` | **AI Praktis, Tools Gratis & Otomasi Kerja Harian** (untuk pemula, guru, admin/staf, UMKM — bahasa santai, langsung praktik) |
| **Threads** | Elek Tur Ngganteng | `@elekngganteng` | `69b442dacb039db7d7d9cb47` | **AI Praktis, Tren AI Agent & Komunitas Belajar AI** (obrolan santai harian, *unpopular opinion*, Q&A pemula, update AI Club) |

### Akun Lain di Workspace Repliz (Jangan Disentuh Kecuali Diminta)
| Platform | Nama | Username | `accountId` |
|---|---|---|---|
| **Facebook** | GenZed.id | `News & media website` | `6a3e4cc3e707fd7483aebca8` |
| **Instagram** | GenZed.id | `@genzed.id` | `6a3e4b60e707fd7483aeadaa` |

---

## 5. Strategi & Status Saat Ini (Diperbarui 26 Des 2026)

### A. Ritme Baru & Siklus Perencanaan 3-Hari (Dikunci 26 Des 2026)
- **Kuota Tayang Harian (Senin – Sabtu, SUDAH TERMASUK MADRA):**
  - **Instagram (`@elekngganteng`):** **3 post / hari**
    - *Hari Tanpa MADRA:* `08:00` Single Card/Cheat-Sheet (1 slide) • `13:30` Carousel (5–6 slide) • `19:00` Reels.
    - *Hari Ada MADRA (09:00 Video + 10:00 Album MADRA):* tambah **+1 post baru** pukul `19:00 WIB` (diutamakan **Reels**).
  - **Threads (`@elekngganteng`):** **3 post / hari**
    - *Hari Tanpa MADRA:* `08:00`, `13:00`, `20:00 WIB` (+3 baru).
    - *Hari Ada MADRA (09:00 MADRA):* tambah **+2 post baru** pukul `13:00` & `20:00 WIB`.
  - **LinkedIn (`Ahmad Syarifuddin`):** **1 post / hari**
    - *Hari Tanpa MADRA:* `08:00 WIB` (+1 baru).
    - *Hari Ada MADRA (09:00 MADRA):* **0 post tambahan** agar reach post LinkedIn tidak saling kanibal.
- **Hari Minggu:** **KOSONG (0 post baru dari workspace ini)** — khusus untuk menjalankan **SOP Riset & Evaluasi Pra-Batch**, membalas komentar, dan merencanakan Batch A (Senin–Rabu). *(Khusus Minggu, 27 Des 2026: `T6` polling Threads dari Minggu 1 tetap dibiarkan tayang atas persetujuan user).*
- **Siklus Perencanaan Batch 3-Hari:**
  - **Batch A (Senin – Selasa – Rabu):** disusun setelah evaluasi hari Minggu.
  - **Batch B (Kamis – Jumat – Sabtu):** disusun setelah evaluasi tengah pekan hari Rabu.
  - *(Catatan Kalender MADRA: MADRA Season 01 terjadwal tiap 2 hari sekali — 28 Des, 30 Des, 1 Jan, 3 Jan, 5 Jan, hingga EP 12 Finale pada 7 Jan 2027 pukul `09:00–10:00 WIB`).*

### B. Temuan Evaluasi Minggu 1 (Data Live Repliz 22–26 Des 2026)
- **11/15 konten Minggu 1 sukses tayang (0 error)**, 4 sisa masih `pending` (`T6` Min 27 Des 19:00; `L3`, `T7`, `IG5` Sen 28 Des — dengan rencana geser `L3` ke Sel 29 Des 08:00 WIB agar tidak tabrakan hari dengan LinkedIn MADRA EP 07).
- **Sinyal Pemenang Threads:** `T3` (*"Unpopular opinion: maksimalkan dulu Google Sheets + Apps Script sebelum beli software mahal"*, Kam 24 Des) meledak ke **`3.073 views`** (dari baseline 70–188/hari) dan memicu **12 komentar diskusi organik** (terbagi antara pengguna yang baru sebatas rumus Excel/Sheets vs power-user GForm+Sheets+Apps Script+AI). `T2` (rumus prompt) meraih `439 views`, `T4` (data aman) `324 views`.
- **Sinyal Pemenang Instagram:** Format **Reels** jauh mengungguli Carousel pada ukuran akun saat ini (46 followers): `IG4` (*Reels 3 Data Jangan Masuk AI* — hook *"Stop!"*) menembus **`106 reach`** (rekor tertinggi 30 hari) dan `IG2` (*Reels Rumus Prompt P-T-F*) meraih **`37 reach`**, sedangkan Carousel `IG1` & `IG3` masih di `9 reach`.
- **Status Batch Aktif (Batch 28–30 Des 2026 — 100% Terjadwal: 21 dari 21 Slot `pending` di Repliz):**
  - **LinkedIn (3/3 terjadwal):** MADRA EP 07 (Sen 28 Des `09:00`), `L3` Sheets+Apps Script (Sel 29 Des `08:00`), MADRA EP 08 (Rab 30 Des `09:00`).
  - **Threads (9/9 terjadwal):** MADRA (Sen & Rab `09:00`) + `T7` (Sen `12:00`) + `B1-T1` s.d. `B1-T6` semuanya `pending` di Repliz.
  - **Instagram (9/9 terjadwal):**
    - MADRA Video & Album (Sen 28 Des & Rab 30 Des `09:00` & `10:00`) + `IG5` Reels Paket Gratis (Sen 28 Des `19:00`).
    - `B1-IG1` Single Card (*Poster Cheat-Sheet Excel vs Sheets+AI*, Sel 29 Des `08:00 WIB`) & `B1-IG2` Carousel 6-Slide (*UI Mockup Apps Script Pertama*, Sel 29 Des `13:30 WIB`).
    - `B1-IG3` Reels 1080p (*Stop Bikin 12 File Rekap Terpisah di 2027 — Pola 1 Tab Master*, Sel 29 Des `19:00 WIB`) & `B1-IG4` Reels 1080p (*NotebookLM Bedah PDF Tebal Anti-Ngawur*, Rab 30 Des `19:00 WIB`) — diekspor 1080p via Motlab, di-host di GitHub Raw, dan sudah terjadwal `pending` di Repliz.
  - **Checkpoint Berikutnya:** Rabu, 30 Des 2026 sore/malam — jalankan `konten/evaluasi_repliz.ps1` (SOP Pra-Batch) untuk mengevaluasi sinyal Senin–Rabu sebelum menyusun **Batch B (Kamis 31 Des 2026 – Sabtu 2 Jan 2027)**.

---

## 6. Aturan Kerja untuk Agen
1. **WAJIB Riset & Evaluasi Sebelum Menyusun Draf/Rencana:** Setiap kali akan membuat rencana atau draf batch baru, jalankan `konten/evaluasi_repliz.ps1` (atau panggil endpoint statistik/komentar/jadwal Repliz) + lakukan riset konteks/tren terbaru terlebih dahulu. Tuliskan ringkasan evaluasinya di bagian atas dokumen draf sebelum menulis naskah.
2. **Hitung MADRA dalam Kuota Harian, Tapi Jangan Sentuh Kontennya:** Jangan membuat draf, mengedit, atau menghapus jadwal MADRA. Cukup baca jadwal MADRA di `GET /public/schedule` untuk mengurangi sisa kuota harian (`IG 3x, Threads 3x, LinkedIn 1x`) dan pastikan hari Minggu bersih dari posting baru non-MADRA.
3. **Keamanan Kredensial:** Jangan pernah mencetak, menampilkan di log/chat, atau meng-commit isi `.env` (`REPLIZ_ACCESS_KEY`, `REPLIZ_SECRET_KEY`). Baca `.env` langsung di memori skrip saat memanggil API.
4. **Batas Akun:** Hanya kerjakan 3 akun fokus utama (`@elekngganteng` IG & Threads, serta LinkedIn `Ahmad Syarifuddin`). Jangan sentuh akun `GenZed.id` kecuali diminta eksplisit.
5. **Konfirmasi Sebelum Publish/Schedule:** Tunjukkan hasil evaluasi, draf copy, & tabel jadwal ke user untuk disetujui sebelum mengeksekusi `POST /public/schedule` atau `PUT /public/schedule/{id}`, kecuali user sudah memberi instruksi langsung untuk menjadwalkan.
6. **Adaptasi Tone per Platform:** Jangan copy-paste mentah antar platform.
   - *LinkedIn:* profesional, jernih, reflektif, berbasis pengalaman & studi kasus.
   - *Instagram:* hook kontras/peringatan di 3 detik pertama atau judul Slide 1, ringkas, visual, praktis.
   - *Threads:* santai, jujur, *unpopular opinion* / adu kebiasaan nyata, pendek (2–5 kalimat), ditutup pertanyaan spesifik.
7. **Jaga Kebersihan Konteks:** Perbarui bagian **Strategi & Status Saat Ini** di `agent.md` setiap kali ada hasil evaluasi baru, batch baru dijadwalkan, atau perubahan strategi.
