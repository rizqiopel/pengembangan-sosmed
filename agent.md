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
| `draf_konten_batch_28_30_des.md` | Laporan evaluasi Minggu 1 + arsip draf **Batch A (Sen 28 – Rab 30 Des 2026)** — 21/21 slot selesai tayang. |
| `draf_konten_batch_31_des_2_jan.md` | Laporan evaluasi Batch A (31 Des 2026) + draf 17 konten baru **Batch B (Kam 31 Des 2026 – Sab 2 Jan 2027)** *(menunggu persetujuan user sebelum penjadwalan/render)*. |
| `konten/minggu_1/` | Aset visual Carousel PNG, proyek Reels motlab + VO, PDF/banner lead magnet *Paket Gratis 10 Prompt + Sheets*, & skrip penjadwalan Repliz. |
| `konten/lead_magnet_rekap_2027/` | Paket lead magnet siap pakai **Sistem Rekap 2027** (`Sistem_Rekap_2027.xlsx`, `Sistem_Rekap_2027_AppsScript.gs`, dan `Paket_Gratis_Sistem_Rekap_2027_dan_10_Prompt_AI.pdf`) — *status lokal: belum di-commit*. |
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
| **Instagram** | Koro Kids | `@korokids.id` | `6b30a56acb2cc1a650a5007e` |
| **Facebook** | Clipper Rp | `Business` | `6b30ac14cb2cc1a650a53966` |

---

## 5. Strategi & Status Saat Ini (Diperbarui 31 Des 2026)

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

### B. Temuan Evaluasi Live Repliz (Diperbarui 31 Des 2026)
- **Batch A (Sen 28 – Rab 30 Des 2026): 100% Selesai Tayang (`21/21` slot `success`, `0` gagal).** Antrean non-MADRA saat ini kosong (`0` pending); yang tersisa pada 3 akun fokus hanya jadwal **MADRA Season 01** (16 slot: EP 09 Jum 1 Jan, EP 10 Min 3 Jan, EP 11 Sel 5 Jan, EP 12 Finale Kam 7 Jan pukul `09:00–10:00 WIB`).
- **Lonjakan Performa Instagram (`@elekngganteng`):** Followers `48` *(+2)* | 30d Reach **`945`** *(naik >4,5× dari `208`)* | Views **`1.533`** *(dari `545`)* | Likes `26` | Saves **`13`** *(naik dari `3`)* | Shares `2` | LinkTaps `0`.
  - **Rekor Baru:** Selasa, 29 Des menembus **`623 reach`** (`B1-IG1` Single Card, `B1-IG2` Carousel, `B1-IG3` Reels *1 Tab Master 2027*), disusul Rabu, 30 Des **`123 reach`** (`B1-IG4` Reels *NotebookLM* + MADRA EP 08). Senin, 28 Des hanya `11 reach` (`IG5` promosi langsung).
  - **Konversi Lead Pertama IG:** `@ojek_payuung` berkomentar **`"mau"`** pada `B1-IG3` (29 Des) — masih berstatus `pending`, perlu dibalas & dikirim tautan paket `Sistem_Rekap_2027`.
- **Performa Threads (`@elekngganteng`):** Followers `27` *(+1)* | 30d Views `6.593` | Likes `73` *(+9)* | Replies `49` | Reposts `5`. Batch A stabil di `386` (Sen), `220` (Sel), `155` (Rab) views — masih di bawah puncak `T3` (24 Des, `3.073 views`). Komentar organik baru (`@heyqiilah` soal *alur kerja*, `@otomasi.ai.id` soal *jembatan AI → tabel*) masih `pending` dan sudah dijadikan bahan utama Batch B.
- **Aset Lead Magnet Baru (Lokal, Belum Di-commit):** Folder `konten/lead_magnet_rekap_2027/` berisi `Sistem_Rekap_2027.xlsx`, `Sistem_Rekap_2027_AppsScript.gs` (auto-timestamp + menu custom `⚡ Rekap 2027` + 1-klik ekspor PDF ke Drive), dan `Paket_Gratis_Sistem_Rekap_2027_dan_10_Prompt_AI.pdf` — *distribusi lewat halaman Lynk.id sudah disiapkan user; folder lokal tetap belum di-commit ke repo publik*.
- **Status Batch Aktif (Batch B: Kam 31 Des 2026 – Sab 2 Jan 2027 — Hari 1 `7/7` Sukses Tayang, Sisa `14` Slot `pending`):**
  - **Progres Tayang (Diperbarui 31 Des 2026 `22:26 WIB`):** Seluruh **7/7 slot Kam 31 Des sukses tayang (`success`, `0` gagal)** termasuk `B2-IG3` Reels 1080p (`19:30 WIB`). Tersisa **14 slot `pending`** di Batch B untuk Jum 1 Jan – Sab 2 Jan (`10` konten baru + `4` MADRA EP 09), sehingga total antrean `pending` di 3 akun fokus = **26** (termasuk `12` slot MADRA EP 10–12).
  - **Threads (8/8 terjadwal):** `B2-T1`..`B2-T3` tayang `success`; `B2-T4`..`B2-T8` `pending` (Jum `13:00/20:00`, Sab `08:00/13:00/20:00 WIB`).
  - **LinkedIn (2/2 terjadwal):** `B2-L1` tayang `success`; `B2-L2` `pending` (Sab `08:00 WIB`).
  - **Instagram Feed Statis (4/4 terjadwal, 14 PNG di GitHub Raw):** `B2-IG1` & `B2-IG2` tayang `success`; `B2-IG5` (Sab `08:00`) & `B2-IG6` (Sab `13:30`) `pending`.
  - **Instagram Reels (3/3 diekspor `1080p` via Motlab, di-host di GitHub Raw):**
    - `B2-IG3` (`reels_b2_ig3_rekap_2027-1080p.mp4` — 44,67 dtk, 5,56 MB, Kam 31 Des `19:30 WIB` — **`success`**)
    - `B2-IG4` (`reels_b2_ig4_ai_ke_tabel-1080p.mp4` — 35,57 dtk, 4,50 MB, Jum 1 Jan `19:00 WIB` — `pending`)
    - `B2-IG7` (`reels_b2_ig7_siap_senin_15m-1080p.mp4` — 40,93 dtk, 4,23 MB, Sab 2 Jan `19:00 WIB` — `pending`)
  - **Tindak Lanjut Komentar:** `@ojek_payuung` (`"mau"` di IG) sudah **selesai dibalas & DM dikirim (`resolved` di Repliz)** oleh user. Komentar Threads per 31 Des 2026 (termasuk `@imron_juna`, `@heyqiilah`, `@otomasi.ai.id`, dan diskusi sebelumnya) **sudah dijawab langsung oleh user lewat HP** *(catatan: statusnya di API Repliz bisa tetap tampil `pending` karena dibalas dari aplikasi Threads, jadi jangan dianggap belum dibalas pada evaluasi berikutnya)*.
  - **Checkpoint Berikutnya:** Minggu, 3 Jan 2027 — jalankan `konten/evaluasi_repliz.ps1` (SOP Pra-Batch) untuk mengevaluasi Batch B dan menyusun Batch A pekan pertama kerja 2027 (Senin 4 – Rabu 6 Jan 2027).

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
