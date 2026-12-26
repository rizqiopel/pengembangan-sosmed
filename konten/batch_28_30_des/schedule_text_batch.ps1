param(
  [switch]$Execute
)

# Penjadwalan Teks Batch 28-30 Des 2026:
# 1) Geser L3 LinkedIn (6b28bcf13679a280e07dac0e) dari Sen 28 Des 08:00 -> Sel 29 Des 08:00 WIB
# 2) Jadwalkan 6 post Threads baru (B1-T1 s.d. B1-T6)

$ErrorActionPreference = "Stop"
$envPath = Join-Path $PSScriptRoot "..\..\.env"
if (-not (Test-Path $envPath)) {
  throw "File .env tidak ditemukan di $envPath"
}

$envMap = @{}
Get-Content $envPath | ForEach-Object {
  if ($_ -match '^\s*([^#=]+)=(.*)$') { $envMap[$matches[1].Trim()] = $matches[2].Trim().Trim('"').Trim("'") }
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
$L3_ID       = "6b28bcf13679a280e07dac0e"

# --- 1. Geser L3 LinkedIn ke Selasa, 29 Des 2026 08:00 WIB ---
$l3Current = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule/$L3_ID" -Method Get -Headers $headers
$l3UpdateBody = @{
  title       = $l3Current.title
  description = $l3Current.description
  type        = $l3Current.type
  medias      = @()
  replies     = @()
  accountId   = $LINKEDIN_ID
  scheduleAt  = "2026-12-29T08:00:00+07:00"
}

if (-not $Execute) {
  Write-Output "[DRY-RUN PUT] L3 LinkedIn ($L3_ID) -> 2026-12-29T08:00:00+07:00"
} else {
  $json = $l3UpdateBody | ConvertTo-Json -Depth 5
  $bytes = [System.Text.Encoding]::UTF8.GetBytes($json)
  $res = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule/$L3_ID" -Method Put -Headers $headers -Body $bytes
  Write-Output "[OK PUT] L3 LinkedIn ($L3_ID) -> scheduleAt=$($res.scheduleAt)"
}

# --- 2. Jadwalkan 6 Post Threads Baru (B1-T1 s.d. B1-T6) ---
$threadsPosts = @(
  @{
    label = "B1-T1 - Threads Sen 28 Des 20:00 WIB"
    body  = @{
      title       = ""
      description = @"
Kemarin ramai banget diskusi di kolom komentar soal Excel vs Google Sheets.

Ada yang bilang: "Pindah dari Excel ke Google Sheets berasa kaku, apalagi kalau cuma dipakai hitung rumus biasa."

Setuju! Kalau cuma adu berat-beratan rumus offline, Excel masih raja. Tapi Google Sheets itu baru kelihatan "sakti"-nya waktu digabung sama Google Form + Apps Script + AI buat kerja bareng otomatis.

Di kantor atau sekolahmu sekarang, lebih sering buka Excel atau Google Sheets?
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-28T20:00:00+07:00"
    }
  },
  @{
    label = "B1-T2 - Threads Sel 29 Des 08:00 WIB"
    body  = @{
      title       = ""
      description = @"
Unpopular opinion jelang 2027:

Kamu nggak butuh koleksi 20 tools AI baru buat kerja lebih cepat tahun depan. Kebanyakan malah cuma di-bookmark doang, dipakai nggak pernah.

Cukup kuasai 2 ini sampai beneran ngelotok:
1. Satu AI chat andalan (Gemini / ChatGPT / Claude) pakai struktur prompt yang jelas
2. Satu sistem Google Sheets rapi buat nampung datanya

Tahun ini ada berapa tools AI yang beneran kamu buka tiap hari?
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-29T08:00:00+07:00"
    }
  },
  @{
    label = "B1-T3 - Threads Sel 29 Des 13:00 WIB"
    body  = @{
      title       = ""
      description = @"
Buat yang kemarin komen: "Saya di Google Sheets baru berani pakai rumus biasa, belum berani nyentuh Apps Script karena nggak bisa coding."

Kabar baiknya: sekarang kamu nggak perlu hafal kodingnya.

Cukup buka Gemini atau ChatGPT, lalu ketik:
- Nama tab Sheets kamu apa
- Urutan kolom A, B, C isinya apa
- Mau dibuat otomatis ngapain (misal: kirim email atau bikin PDF)

Tinggal copas kodenya ke menu Extensions > Apps Script. Mau saya bikinin contoh kasus yang paling gampang buat latihan pertama?
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-29T13:00:00+07:00"
    }
  },
  @{
    label = "B1-T4 - Threads Sel 29 Des 20:00 WIB"
    body  = @{
      title       = ""
      description = @"
Tinggal hitungan hari masuk Januari 2027.

Biasanya minggu-minggu gini terbagi dua kubu:
- Tim Guru: mulai nyicil modul ajar, soal, & administrasi semester genap
- Tim Admin / UMKM: sibuk tutup rekap akhir tahun & nyiapin file pembukuan baru 2027

Kerjaan awal tahun apa yang paling pengen kamu bikin otomatis biar 2027 nggak capek copy-paste lagi? 👇
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-29T20:00:00+07:00"
    }
  },
  @{
    label = "B1-T5 - Threads Rab 30 Des 13:00 WIB"
    body  = @{
      title       = ""
      description = @"
Tips penting buat guru, dosen, atau staf admin yang sering harus baca PDF juknis, kurikulum, atau laporan puluhan halaman:

Jangan langsung lempar ke AI chat biasa kalau nggak mau jawabannya suka ngarang bebas.

Coba pakai NotebookLM (gratis dari Google). Dia cuma menjawab berdasarkan file PDF/dokumen yang kamu upload, lengkap sama nomor kutipan halamannya.

Sudah pernah nyobain NotebookLM, atau baru pertama kali dengar?
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-30T13:00:00+07:00"
    }
  },
  @{
    label = "B1-T6 - Threads Rab 30 Des 20:00 WIB"
    body  = @{
      title       = ""
      description = @"
Mumpung besok sudah malam Tahun Baru, buat yang hari Senin kemarin kelewat:

Paket gratis berisi 10 Prompt AI siap pakai (rumus P-T-F) + struktur Template Google Sheets rekap kerja harian masih bisa diambil ya.

Lumayan banget buat modal beresin sistem kerja pas masuk Januari 2027 minggu depan.

Yang belum kebagian, langsung komen "MAU" di bawah biar saya kirimkan aksesnya 👇
"@
      type        = "text"
      medias      = @()
      accountId   = $THREADS_ID
      scheduleAt  = "2026-12-30T20:00:00+07:00"
    }
  }
)

foreach ($p in $threadsPosts) {
  if (-not $Execute) {
    Write-Output "[DRY-RUN POST] $($p.label) -> $($p.body.scheduleAt)"
  } else {
    $json = $p.body | ConvertTo-Json -Depth 5
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($json)
    $res = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule" -Method Post -Headers $headers -Body $bytes
    Write-Output "[OK POST] $($p.label) -> id=$($res._id)"
  }
}
