$envPath = Join-Path $PSScriptRoot "..\..\.env"
$envMap = @{}
Get-Content $envPath | ForEach-Object {
  $clean = $_.TrimStart([char]0xFEFF)
  if ($clean -match '^([^=]+)=(.*)$') { $envMap[$matches[1].Trim()] = $matches[2].Trim() }
}

$pair = "$($envMap['REPLIZ_ACCESS_KEY']):$($envMap['REPLIZ_SECRET_KEY'])"
$b64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($pair))
$headers = @{
  Authorization  = "Basic $b64"
  Accept         = "application/json"
  "Content-Type" = "application/json; charset=utf-8"
}
$IG_ID = "69c2bd275f0c5e58b4988bce"
$RAW_BASE = "https://raw.githubusercontent.com/rizqiopel/pengembangan-sosmed/main/konten/minggu_1"

function Schedule-Carousel($title, $desc, $scheduleAt, $subFolder, $prefix, $alts) {
  $medias = @()
  for ($i = 1; $i -le $alts.Count; $i++) {
    $num = $i.ToString("00")
    $url = "$RAW_BASE/$subFolder/${prefix}_slide_${num}.png"
    $medias += @{
      type            = "image"
      url             = $url
      thumbnail       = ""
      customThumbnail = $false
      alt             = $alts[$i - 1]
    }
  }
  $payload = @{
    title       = $title
    description = $desc
    type        = "album"
    medias      = $medias
    accountId   = $IG_ID
    scheduleAt  = $scheduleAt
  } | ConvertTo-Json -Depth 6
  $res = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule" -Method Post -Headers $headers -Body ([System.Text.Encoding]::UTF8.GetBytes($payload))
  Write-Output "[SCHEDULED] $title at $scheduleAt"
}

Schedule-Carousel `
  -title "Cara Ikut Gemini Certified Educator (Gratis)" `
  -desc @"
Kemarin banyak yang nanya gimana cara ikut Gemini Certified Educator buat guru umum / non-madrasah.

Tenang, program resmi dari Google ini GRATIS dan terbuka buat pendidik maupun siapa saja yang mau belajar memanfaatkan AI secara benar.

Geser sampai akhir biar nggak bingung alurnya 👉

Save dulu biar nggak lupa, dan komen "GEMINI" kalau mau saya kirimkan link resminya!

#GeminiAI #TipsAI #BelajarAI #GuruDigital #Produktivitas
"@ `
  -scheduleAt "2026-12-22T16:00:00+07:00" `
  -subFolder "ig1_gemini_educator" `
  -prefix "ig1" `
  -alts @(
    "Cover Sertifikasi Resmi AI dari Google Gratis",
    "Apakah guru non-madrasah bisa ikut Gemini Certified Educator",
    "Materi utama Gemini Certified Educator",
    "3 langkah simpel ikut sertifikasi Gemini",
    "Manfaat ikut sertifikasi Gemini Certified Educator",
    "CTA komen GEMINI untuk link resmi"
  )

Schedule-Carousel `
  -title "3 Otomasi Gratis di Google Sheets + Apps Script" `
  -desc @"
Sebelum beli aplikasi mahal, coba kenalan dulu sama Google Apps Script yang sudah gratis di dalam Google Sheets kamu.

Dari kirim email otomatis sampai bikin ratusan surat/sertifikat PDF sekali klik — semua bisa jalan otomatis bahkan saat laptop mati.

Dari 3 otomasi di atas, nomor berapa yang paling kamu butuhin sekarang? Tulis di komentar ya 👇

#GoogleSheets #AppsScript #OtomasiKerja #TipsAdmin #ProduktivitasKerja
"@ `
  -scheduleAt "2026-12-24T16:00:00+07:00" `
  -subFolder "ig3_sheets_automation" `
  -prefix "ig3" `
  -alts @(
    "Cover 3 Otomasi Gratis di Google Sheets",
    "Fitur tersembunyi Google Apps Script di Google Sheets",
    "Otomasi 1 kirim email otomatis dari Google Form",
    "Otomasi 2 generate surat dan sertifikat PDF sekali klik",
    "Otomasi 3 rekap dan pengingat otomatis tiap pagi",
    "CTA komen SHEETS untuk tutorial langkah demi langkah"
  )

Write-Output "ALL_CAROUSELS_SCHEDULED"
