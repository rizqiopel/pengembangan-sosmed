param(
  [switch]$Execute,
  [string]$Resolution = "720p"
)

# Penjadwalan 2 Reels Batch 28-30 Des 2026 setelah file MP4 diekspor dari Motlab Viewer & di-push ke GitHub:
# - B1-IG3 -> Selasa, 29 Des 2026 19:00 WIB
# - B1-IG4 -> Rabu, 30 Des 2026 19:00 WIB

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

$reels = @(
  @{
    folder     = "reels_b1_ig3_satu_tab_2027"
    title      = "Stop Bikin 12 File Rekap Terpisah di 2027 (Pola 1 Tab Master)"
    scheduleAt = "2026-12-29T19:00:00+07:00"
    desc       = @"
Kebiasaan kecil yang bikin kerjaan akhir tahun selalu lembur: memisah data tiap bulan ke file yang berbeda-beda.

Masuk Januari 2027 nanti, coba ubah polanya:
✅ Semua input masuk ke 1 Tab Master sepanjang tahun
✅ Laporan bulanan cukup ditarik otomatis di 1 Tab Ringkasan (pakai rumus FILTER / QUERY yang bisa dibantu Gemini)

Simpan video ini sebelum kamu bikin folder kerja 2027, dan komen "MAU" kalau mau template Google Sheets + 10 Prompt AI gratisnya! 👇

#GoogleSheetsIndonesia #TipsAdmin #KerjaRapi #Persiapan2027 #AIPraktis
"@
  },
  @{
    folder     = "reels_b1_ig4_notebooklm_pdf"
    title      = "Jangan Asal Ringkas PDF Tebal di Chat AI Biasa - Pakai NotebookLM"
    scheduleAt = "2026-12-30T19:00:00+07:00"
    desc       = @"
Pernah minta AI merangkum dokumen panjang, tapi pas dicek ternyata ada poin yang ngarang sendiri?

Buat urusan dokumen kerja, juknis, SOP, atau materi kurikulum yang wajib akurat, coba pakai NotebookLM (gratis dari Google).

Bedanya dengan chat AI biasa:
✅ Hanya menjawab dari sumber dokumen yang kamu masukkan
✅ Ada nomor kutipan langsung ke halaman/paragraf aslinya
✅ Bisa langsung bantu bikin ringkasan, FAQ, sampai draf soal latihan

Simpan Reels ini & bagikan ke rekan guru atau staf kantor yang sering berhadapan sama PDF puluhan halaman! 👍

#NotebookLM #GeminiAI #TipsGuru #TipsKantor #AIPraktis
"@
  }
)

foreach ($r in $reels) {
  $mp4Name = "$($r.folder)-$Resolution.mp4"
  $localMp4 = Join-Path $PSScriptRoot "$($r.folder)\out\$mp4Name"
  if ($Execute -and -not (Test-Path $localMp4)) {
    throw "File MP4 belum ditemukan di $localMp4. Ekspor dulu dari Motlab Viewer!"
  }
  $url = "$RAW_BASE/$($r.folder)/out/$mp4Name"
  $payload = @{
    title       = $r.title
    description = $r.desc
    type        = "video"
    medias      = @(
      @{
        alt             = ""
        customThumbnail = $false
        type            = "video"
        thumbnail       = ""
        url             = $url
      }
    )
    accountId   = $IG_ID
    scheduleAt  = $r.scheduleAt
  }
  if (-not $Execute) {
    Write-Output "[DRY-RUN] $($r.title) -> $($r.scheduleAt) | $url"
  } else {
    $json = $payload | ConvertTo-Json -Depth 6
    $res = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule" -Method Post -Headers $headers -Body ([System.Text.Encoding]::UTF8.GetBytes($json))
    Write-Output "[OK] $($r.title) -> id=$($res._id)"
  }
}
