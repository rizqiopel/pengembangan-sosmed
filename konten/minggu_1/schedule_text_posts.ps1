param(
  [switch]$Execute
)

# Skrip penjadwalan Minggu 1 (7 Threads + 3 LinkedIn) via Repliz Public API
# Default mode: DryRun (hanya menampilkan preview). Tambahkan -Execute untuk benar-benar menjadwalkan.

$envPath = Join-Path $PSScriptRoot "..\..\.env"
if (-not (Test-Path $envPath)) {
  throw "File .env tidak ditemukan di $envPath"
}

$envMap = @{}
Get-Content $envPath | ForEach-Object {
  if ($_ -match '^([^=]+)=(.*)$') { $envMap[$matches[1].Trim()] = $matches[2].Trim() }
}

$pair = "$($envMap['REPLIZ_ACCESS_KEY']):$($envMap['REPLIZ_SECRET_KEY'])"
$b64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($pair))
$headers = @{
  Authorization  = "Basic $b64"
  Accept         = "application/json"
  "Content-Type" = "application/json; charset=utf-8"
}

$THREADS_ID  = "69b442dacb039db7d7d9cb47"
$LINKEDIN_ID = "6b214b6dbef403667570f821"

$posts = @(
  # === THREADS (7 post harian) ===
  @{
    label = "T1 - Threads Sel 22 Des 12:00 WIB"
    body  = @{
      title       = ""
      description = @"
Jujur deh, kerjaan harian apa yang paling sering bikin kamu capek karena harus diulang-ulang terus tiap minggu?

Entah itu rekap data, bikin surat, balas chat, atau rapihin file Excel.

Tulis di bawah, siapa tahu bisa dibikinin cara simpelnya pakai AI atau Google Sheets 👇
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-22T12:00:00+07:00"
    }
  },
  @{
    label = "T2 - Threads Rab 23 Des 12:00 WIB"
    body  = @{
      title       = ""
      description = @"
Banyak yang bilang "AI jawabannya kaku dan ngawur".

Padahal 80% masalahnya bukan di AI-nya, tapi kita cuma ngetik 1 kalimat tanpa konteks.

Coba tambahin 3 hal ini tiap prompt:
1. Perannya siapa
2. Untuk siapa hasilnya
3. Format output yang dimau

Bedanya langsung kerasa. Kamu tim Gemini, ChatGPT, atau Claude?
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-23T12:00:00+07:00"
    }
  },
  @{
    label = "T3 - Threads Kam 24 Des 12:00 WIB"
    body  = @{
      title       = ""
      description = @"
Unpopular opinion: sebelum buru-buru langganan software mahal, coba maksimalkan dulu Google Sheets + Apps Script.

Gratis, jalan di cloud, dan bisa otomatisasi banyak kerjaan admin (kirim email otomatis, rekap form, sampai generate PDF).

Di sini ada yang sudah pernah ngulik Apps Script, atau baru dengar?
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-24T12:00:00+07:00"
    }
  },
  @{
    label = "T4 - Threads Jum 25 Des 16:00 WIB"
    body  = @{
      title       = ""
      description = @"
Pakai AI itu wajib cerdas, tapi jangan asal copas semua data ke kolom chat.

Aturan main simpel yang selalu saya pakai:
- NIK, nomor HP, data pribadi sensitif → samarkan dulu
- Masukkan strukturnya saja, bukan identitas aslinya

Menurut kamu, masih banyak nggak orang yang asal upload data sensitif ke AI?
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-25T16:00:00+07:00"
    }
  },
  @{
    label = "T5 - Threads Sab 26 Des 10:00 WIB"
    body  = @{
      title       = ""
      description = @"
Banyak yang pengen belajar AI tapi mentok di kalimat: "Mulainya dari mana ya, mas? Takut ketinggalan."

Tenang, nggak perlu langsung ngerti istilah teknis yang ribet. Mulai saja dari 1 kerjaan yang paling bikin capek hari ini, lalu cari cara biar AI bantu 50%-nya.

Yang domisili Tulungagung & sekitarnya, kemarin ada yang nanya komunitas belajar AI — masih minat kalau kita bikin sesi ngobrol santai bareng?
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-26T10:00:00+07:00"
    }
  },
  @{
    label = "T6 - Threads Min 27 Des 19:00 WIB"
    body  = @{
      title       = ""
      description = @"
Lagi nyiapin materi konten buat minggu depan. Kamu lebih butuh yang mana?

A. Kumpulan prompt AI buat bikin surat, laporan & materi ajar cepat
B. Tutorial otomasi Google Sheets biar nggak copy-paste manual
C. Cara bikin AI Agent sederhana buat bantu kerja harian

Pilih A, B, atau C di komentar ya 👇
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-27T19:00:00+07:00"
    }
  },
  @{
    label = "T7 - Threads Sen 28 Des 12:00 WIB"
    body  = @{
      title       = ""
      description = @"
Saya lagi nyiapin 1 paket gratis berisi:
- Template Google Sheets rapi untuk kerja admin/harian
- 10 Prompt AI siap pakai (tinggal ganti bagian dalam kurung)

Biar nggak salah sasaran, komen "MAU" kalau kamu butuh. Nanti begitu beres saya kirim link-nya langsung.
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-28T12:00:00+07:00"
    }
  },

  # === LINKEDIN (3 post) ===
  @{
    label = "L1 - LinkedIn Rab 23 Des 08:00 WIB"
    body  = @{
      title       = "Kenapa Banyak Proyek Otomasi Gagal"
      description = @"
Banyak inisiatif otomasi di tim atau lembaga gagal bukan karena AI-nya kurang canggih.

Tapi karena proses kerjanya sendiri belum rapi.

Kalau alur manualnya masih berantakan, memasang AI atau aplikasi baru justru cuma mempercepat kekacauan.

Dari pengalaman membangun sistem web dan otomasi untuk berbagai kebutuhan administrasi, saya selalu memulai dari 3 langkah sederhana sebelum menulis satu baris kode pun:

1. Petakan bottleneck paling mahal waktunya (bukan yang paling keren secara teknologi).
2. Rapikan struktur data dasarnya dulu (satu sumber kebenaran, bukan 5 file berbeda).
3. Mulai dari otomasi kecil yang langsung terasa dampaknya dalam 1 minggu.

Teknologi terbaik untuk tim kecil, UMKM, atau lembaga pendidikan bukan yang paling kompleks — melainkan yang benar-benar dipakai setiap hari tanpa bikin stres penggunanya.

Di tempat kerja Anda sekarang, proses manual apa yang paling sering menyita waktu tim?

#WorkflowAutomation #AIImplementation #Produktivitas #WebDevelopment
"@
      type        = "text"
      medias      = @()
      accountId   = $LINKEDIN_ID
      scheduleAt  = "2026-12-23T08:00:00+07:00"
    }
  },
  @{
    label = "L2 - LinkedIn Jum 25 Des 08:00 WIB"
    body  = @{
      title       = "AI dan Keamanan Data di Lingkungan Kerja"
      description = @"
"Kalau pakai AI untuk bantu kerja administrasi, bagaimana dengan keamanan datanya?"

Ini pertanyaan yang sangat valid — dan seharusnya selalu muncul sebelum kita mengadopsi AI di lingkungan kerja, bisnis, maupun lembaga pendidikan.

Sebagai praktisi yang sehari-hari membangun solusi web dan AI (serta mendalami ekosistem AI untuk edukasi), ada 3 prinsip praktis yang selalu saya terapkan:

1. Prinsip Minimasi Data
Jangan pernah memasukkan data identitas sensitif (NIK, nomor telepon pribadi, data finansial mentah) ke prompt AI publik. Gunakan data dummy atau samarkan kolom sensitifnya terlebih dahulu.

2. Pisahkan Logika & Data
Gunakan AI untuk membantu merancang struktur, rumus, template, atau kode otomasi — lalu jalankan pengolahan data aslinya di sistem internal atau Google Workspace yang kontrol aksesnya jelas.

3. Batas Kewenangan (Role-Based Access)
Jika membangun asisten AI internal, pastikan sistem tahu siapa yang bertanya dan data apa yang boleh ditampilkan.

AI bukan alasan untuk mengabaikan privasi. Justru ketika kita disiplin soal batas data sejak awal, adopsi AI di organisasi jadi jauh lebih aman dan berkelanjutan.

Bagaimana kebijakan atau kebiasaan penggunaan AI di tim Anda saat ini?

#AIEthics #DataPrivacy #AIBuilder #DigitalTransformation
"@
      type        = "text"
      medias      = @()
      accountId   = $LINKEDIN_ID
      scheduleAt  = "2026-12-25T08:00:00+07:00"
    }
  },
  @{
    label = "L3 - LinkedIn Sen 28 Des 08:00 WIB"
    body  = @{
      title       = "Google Sheets + Apps Script untuk UMKM & Instansi"
      description = @"
Salah satu alat otomasi paling "underestimated" untuk UMKM dan instansi dengan anggaran terbatas: Google Sheets + Google Apps Script.

Banyak organisasi merasa harus langsung mengeluarkan biaya besar untuk software enterprise, padahal 70% kebutuhan hariannya bisa diselesaikan dengan rapi menggunakan ekosistem yang sudah mereka punya.

Beberapa contoh nyata yang bisa dibangun di atas Google Sheets + Apps Script:
- Generate surat, sertifikat, atau invoice PDF secara otomatis dari isian form.
- Kirim notifikasi email/WhatsApp otomatis saat ada data baru masuk.
- Integrasi dengan API AI untuk merangkum laporan atau mengklasifikasikan data secara otomatis.
- Sinkronisasi data antar-divisi tanpa saling timpa file Excel.

Biaya infrastrukturnya hampir nol, tim tidak perlu adaptasi dari awal, dan jika suatu saat skala bisnis membesar, struktur datanya sudah siap dimigrasi ke aplikasi web custom (seperti Laravel/React).

Jika organisasi atau bisnis Anda sedang memetakan pekerjaan berulang yang ingin diotomatisasi — baik lewat Apps Script, integrasi AI, maupun aplikasi web custom — silakan diskusi di komentar atau cek portofolio proyek saya di rizqiopel.my.id.

#GoogleAppsScript #Automation #WebDeveloper #AIBuilder #UMKM
"@
      type        = "text"
      medias      = @()
      accountId   = $LINKEDIN_ID
      scheduleAt  = "2026-12-28T08:00:00+07:00"
    }
  }
)

foreach ($p in $posts) {
  if (-not $Execute) {
    Write-Output "[DRY-RUN] $($p.label) -> $($p.body.scheduleAt)"
  } else {
    $json = $p.body | ConvertTo-Json -Depth 5
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($json)
    try {
      $res = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule" -Method Post -Headers $headers -Body $bytes
      Write-Output "[OK] $($p.label) -> id=$($res._id)"
    } catch {
      Write-Output "[FAIL] $($p.label) -> $($_.Exception.Message)"
    }
  }
}
