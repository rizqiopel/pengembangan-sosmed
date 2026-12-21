# Agent Context — Pengembangan Sosial Media

File ini adalah pegangan konteks cepat agar agen baru yang masuk ke workspace ini langsung paham tujuan proyek, aset, kredensial, daftar akun Repliz, strategi aktif, dan aturan kerja.

---

## 1. Ringkasan Proyek
- **Workspace:** `H:\01_Projects\00_pengembangan_sosmed`
- **Tujuan:** Mengembangkan sosial media organik & monetisasi bertahap (affiliate / produk digital / jasa) untuk 3 akun fokus utama menggunakan kerangka dari 2 e-book di workspace dan otomasi penjadwalan via **Repliz Public API**.
- **Batasan Penting:** **Lewati topik/serial MADRA.** Konten MADRA sudah dibuat dan dikelola secara terpisah oleh user di luar workspace ini. Jangan membuat draf atau rencana konten MADRA kecuali diminta secara eksplisit; cukup cek jadwal Repliz agar slot posting baru tidak bentrok jam dengan jadwal MADRA.
- **Bahasa Komunikasi:** Bahasa Indonesia (sesuai karakter tiap platform).
- **Zona Waktu Target:** WIB (`+07:00`).

---

## 2. Peta File Penting di Workspace
| File | Fungsi |
|---|---|
| `agent.md` | Konteks utama lintas sesi/agen (file ini). |
| `rencana_pengembangan_sosmed.md` | Rencana pengembangan 30 hari untuk IG & Threads `@elekngganteng` + LinkedIn `Ahmad Syarifuddin` (di luar MADRA). |
| `pabrik_cuan_dari_konten_creator_senja.md` | Referensi e-book 1: sistem 7 Stasiun, rumus 4:1 (bantu vs jual), struktur Hook–Isi–Ajakan, alur komen `"MAU"` → DM → checkout. |
| `peta_niche_cuan_creator_senja.md` | Referensi e-book 2: Skor Niche 25, 15 niche faceless, rumus sub-niche, tangga cuan, dan zona merah. |
| `.env` | Kredensial Repliz Public API (`REPLIZ_ACCESS_KEY`, `REPLIZ_SECRET_KEY`). **Rahasia — sudah masuk `.gitignore`.** |

---

## 3. Integrasi Repliz Public API
Workspace ini sudah terhubung langsung ke **Repliz Public API** menggunakan kredensial di `.env`.

- **Base URL:** `https://api.repliz.com/public`
- **Dokumentasi Resmi:** `https://docs.repliz.com/`
- **Autentikasi:** HTTP Basic Auth (`REPLIZ_ACCESS_KEY` sebagai username, `REPLIZ_SECRET_KEY` sebagai password).
- **Endpoint Utama:**
  - `GET /public/account?page=1&limit=20` — Daftar akun sosial media terhubung.
  - `GET /public/schedule?page=1&limit=30` — Daftar jadwal posting.
  - `POST /public/schedule` — Buat jadwal posting baru.
  - `GET /public/schedule/{id}` / `PUT /public/schedule/{id}` / `DELETE /public/schedule/{id}` — Detail, ubah, hapus jadwal.
- **Struktur Payload `POST /public/schedule`:**
  ```json
  {
    "title": "",
    "description": "Isi caption / teks post",
    "type": "text | image | video | reel | album | link | story | document",
    "medias": [{ "type": "image", "url": "https://..." }],
    "accountId": "<ACCOUNT_ID>",
    "scheduleAt": "2026-12-22T09:00:00+07:00"
  }
  ```
  *(Untuk post teks tanpa media, gunakan `"medias": []`. Field opsional: `topic`, `meta`, `additionalInfo`, `replies`.)*

- **Catatan Media & Storage:** Endpoint `/public/storage/file/init` mengembalikan `402 upgrade to get more storage` pada paket Repliz saat ini. Untuk menjadwalkan post bergambar/carousel/video via API, gunakan **URL publik HTTPS GitHub Raw** dari repo proyek ini:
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
| **Threads** | Elek Tur Ngganteng | `@elekngganteng` | `69b442dacb039db7d7d9cb47` | **AI Praktis, Tren AI Agent & Komunitas Belajar AI** (obrolan santai harian, Q&A pemula, opini AI, update AI Club) |

### Akun Lain di Workspace Repliz (Jangan Disentuh Kecuali Diminta)
| Platform | Nama | Username | `accountId` |
|---|---|---|---|
| **Facebook** | GenZed.id | `News & media website` | `6a3e4cc3e707fd7483aebca8` |
| **Instagram** | GenZed.id | `@genzed.id` | `6a3e4b60e707fd7483aeadaa` |

---

## 5. Strategi & Status Saat Ini (per 21 Des 2026)
- **Tahap Aktif:** **Minggu 1 (22–28 Des 2026) 100% terjadwal di Repliz (15 dari 15 konten, status `pending`).**
  - **7 post harian Threads** (`@elekngganteng`, T1–T7, 22–28 Des)
  - **3 post LinkedIn** (`Ahmad Syarifuddin`, L1–L3, 23/25/28 Des)
  - **2 Carousel Instagram** (`@elekngganteng`, IG1 Sel 22 Des 16:00 WIB & IG3 Kam 24 Des 16:00 WIB — via GitHub Raw)
  - **3 Reels Instagram** (`@elekngganteng`, IG2 Rab 23 Des 19:00 WIB, IG4 Jum 25 Des 19:00 WIB, IG5 Sen 28 Des 19:00 WIB — dirender via motlab + VO AI `id-ID-ArdiNeural`, di-host di GitHub Raw)
  - **Lead magnet siap kirim:** `konten/minggu_1/paket_gratis_10_prompt_dan_sheets.md` (untuk CTA komen `"MAU"`).
- **Rumus Sub-Niche Terkunci:**
  - **IG & Threads (`@elekngganteng`):** *Tips AI (Gemini/ChatGPT/Claude), Google Sheets/Apps Script & tools kerja gratis + untuk pemula, guru, admin/staf & UMKM + sudut unik: bahasa santai, langsung praktik, tanpa istilah teknis ribet (dari praktisi AI Builder & Gemini Certified Educator).*
  - **LinkedIn (`Ahmad Syarifuddin`):** *Otomasi alur kerja (Apps Script, Web App, AI Agent) + untuk pemilik UMKM, pengelola lembaga/instansi & profesional + sudut unik: studi kasus nyata, solusi hemat biaya, & praktik AI yang aman (mengarah ke `rizqiopel.my.id`).*
- **Jalur Cuan Utama:**
  - **IG & Threads:** Lead magnet gratis via komen `"MAU"` → produk digital murah di Lynk.id (*Paket Prompt Guru/Admin*, *Template Otomasi Google Sheets*) + affiliate tools/AI.
  - **LinkedIn:** Jasa freelance web, dashboard, workflow automation, integrasi AI (`rizqiopel.my.id`), & kolaborasi/workshop.
- **Komposisi Pilar (Rumus 4:1):**
  - 40% Edukasi & Solusi Praktis (demo AI, prompt, Google Sheets/Apps Script)
  - 30% Pengalaman Nyata, Opini Tren AI & Relatable
  - 20% Interaksi, Q&A Pemula & Validasi Ide
  - 10% Pintu Gudang (CTA komen `"MAU"`, lead magnet, produk digital, atau jasa `rizqiopel.my.id`)
- **Ritme Mingguan (Anti-Kanibal):**
  - **Instagram:** 5x/minggu — Reels (Senin, Rabu, Jumat) & Carousel (Selasa, Kamis). *Pisahkan hari Reels dan Carousel.*
  - **Threads:** 6–7x/minggu — post teks pendek/pertanyaan harian.
  - **LinkedIn:** 3x/minggu — Senin, Rabu, Jumat (gaya profesional, jernih, reflektif).

---

## 6. Aturan Kerja untuk Agen
1. **Lewati Konten MADRA:** Jangan membuat rencana, draf, atau menjadwalkan konten terkait MADRA karena dikelola terpisah. Namun tetap cek `GET /public/schedule` agar jadwal konten baru tidak tabrakan jam dengan jadwal MADRA.
2. **Keamanan Kredensial:** Jangan pernah mencetak, menampilkan di log/chat, atau meng-commit isi `.env` (`REPLIZ_ACCESS_KEY`, `REPLIZ_SECRET_KEY`). Baca `.env` langsung di memori skrip saat memanggil API.
3. **Batas Akun:** Hanya kerjakan 3 akun fokus utama (`@elekngganteng` IG & Threads, serta LinkedIn `Ahmad Syarifuddin`). Jangan sentuh akun `GenZed.id` kecuali diminta eksplisit.
4. **Konfirmasi Sebelum Publish/Schedule:** Tunjukkan draf copy & jadwal ke user untuk disetujui sebelum mengeksekusi `POST /public/schedule`, kecuali user sudah memberi instruksi langsung untuk menjadwalkan.
5. **Adaptasi Tone per Platform:** Jangan copy-paste mentah antar platform.
   - *LinkedIn:* profesional, jernih, reflektif, fokus insight & pengalaman kerja.
   - *Instagram:* hook kuat 3 detik/slide 1, ringkas, visual, praktis.
   - *Threads:* santai, jujur, pendek (2–5 kalimat), sering ditutup pertanyaan terbuka.
6. **Jaga Kebersihan Konteks:** Perbarui bagian **Strategi & Status Saat Ini** di `agent.md` setiap kali sub-niche sudah dikunci, ada batch konten baru dijadwalkan, atau ada perubahan strategi penting.
