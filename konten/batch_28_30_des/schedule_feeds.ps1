param(
  [switch]$Execute
)

# Penjadwalan Feed IG Batch 28-30 Des 2026 via Repliz Public API:
# - B1-IG1 (Single Card 1-Slide, type="image") -> Selasa, 29 Des 2026 08:00 WIB
# - B1-IG2 (Carousel 6-Slide, type="album")    -> Selasa, 29 Des 2026 13:30 WIB

$ErrorActionPreference = "Stop"
$envPath = Join-Path $PSScriptRoot "..\..\.env"
$envMap = @{}
Get-Content $envPath | ForEach-Object {
  $clean = $_.TrimStart([char]0xFEFF)
  if ($clean -match '^\s*([^#=]+)=(.*)$') { $envMap[$matches[1].Trim()] = $matches[2].Trim().Trim('"').Trim("'") }
}

$pair = "$($envMap['REPLIZ_ACCESS_KEY']):$($envMap['REPLIZ_SECRET_KEY'])"
$b64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($pair))
$headers = @{
  Authorization  = "Basic $b64"
  Accept         = "application/json"
  "Content-Type" = "application/json; charset=utf-8"
}

$IG_ID = "69c2bd275f0c5e58b4988bce"
$RAW_BASE = "https://raw.githubusercontent.com/rizqiopel/pengembangan-sosmed/main/konten/batch_28_30_des"

# 1) B1-IG1 Single Card (image)
$ig1Payload = @{
  title       = "Cheat-Sheet Pembagian Tugas: Excel vs Google Sheets + AI"
  description = @"
Kemarin ramai diskusi soal "Enakan Excel atau Google Sheets?".

Jawabannya: dua-duanya juara kalau dipakai di medan yang tepat.

Kalau olah data ratusan ribu baris sendirian secara offline → Excel masih sulit dikalahkan.
Tapi kalau urusannya kolaborasi tim, input dari Form, kirim notifikasi otomatis, sampai integrasi AI gratis lewat Apps Script → Google Sheets juaranya.

Simpan contekan 1 layar ini, dan share ke teman kerjamu yang masih sering kirim file "Laporan_Final_Revisi_Fix_Banget.xlsx" 😄👇

#GoogleSheets #TipsExcel #OtomasiKerja #TipsAdmin #AIPraktis
"@
  type        = "image"
  medias      = @(
    @{
      type            = "image"
      url             = "$RAW_BASE/b1_ig1_excel_vs_sheets/b1_ig1_slide_01.png"
      thumbnail       = ""
      customThumbnail = $false
      alt             = "Cheat-Sheet Pembagian Tugas Excel vs Google Sheets dan AI"
    }
  )
  accountId   = $IG_ID
  scheduleAt  = "2026-12-29T08:00:00+07:00"
}

# 2) B1-IG2 Carousel 6-Slide (album)
$ig2Alts = @(
  "Cover Stop Takut Coding Pasang Otomasi Google Sheets Pertama 3 Menit",
  "Menjawab komentar audiens cara mulai Apps Script dibantu AI",
  "Langkah 1 klik menu Extensions lalu Apps Script di Google Sheets",
  "Langkah 2 contek prompt AI pembuat kode Google Apps Script",
  "Langkah 3 paste kode di editor Kode.gs lalu simpan Ctrl+S",
  "Rangkuman 3 langkah dan CTA komen SKRIP"
)
$ig2Medias = @()
for ($i = 1; $i -le $ig2Alts.Count; $i++) {
  $num = $i.ToString("00")
  $ig2Medias += @{
    type            = "image"
    url             = "$RAW_BASE/b1_ig2_apps_script_pemula/b1_ig2_slide_${num}.png"
    thumbnail       = ""
    customThumbnail = $false
    alt             = $ig2Alts[$i - 1]
  }
}

$ig2Payload = @{
  title       = "Cara Pasang Otomasi Google Sheets Pertama Tanpa Coding (3 Menit)"
  description = @"
Banyak yang mengira Google Apps Script itu cuma buat programmer.

Padahal di era AI sekarang, tugasmu cuma menjelaskan urutan kolom di Google Sheets — biar Gemini atau ChatGPT yang menuliskan kodenya untukmu.

Mulai saja dari eksperimen 3 menit di slide ke-4: bikin kolom "Waktu Selesai" terisi tanggal otomatis begitu status pekerjaan diubah jadi "Selesai".

Save dulu panduannya biar gampang dipraktikkan di laptop, dan komen "SKRIP" kalau mau saya buatkan seri kasus otomasi pemula lainnya! 👇

#GoogleAppsScript #GoogleSheets #BelajarAI #TipsKerja #Produktivitas
"@
  type        = "album"
  medias      = $ig2Medias
  accountId   = $IG_ID
  scheduleAt  = "2026-12-29T13:30:00+07:00"
}

foreach ($item in @($ig1Payload, $ig2Payload)) {
  if (-not $Execute) {
    Write-Output "[DRY-RUN] $($item.title) ($($item.type)) -> $($item.scheduleAt)"
  } else {
    $json = $item | ConvertTo-Json -Depth 6
    $res = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule" -Method Post -Headers $headers -Body ([System.Text.Encoding]::UTF8.GetBytes($json))
    Write-Output "[OK] $($item.title) -> id=$($res._id)"
  }
}
