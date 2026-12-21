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

$reels = @(
  @{
    title      = "3 Rumus Prompt P-T-F Biar Jawaban AI Nggak Kaku"
    scheduleAt = "2026-12-23T19:00:00+07:00"
    url        = "$RAW_BASE/reels_ig2_prompt_ptf/out/reels_ig2_prompt_ptf-720p.mp4"
    desc       = @"
AI itu bukan dukun — semakin jelas konteks yang kamu kasih, semakin rapi hasilnya.

Cukup ingat rumus P-T-F setiap kali nulis prompt:
1. Peran (AI jadi siapa)
2. Target & Konteks (buat siapa & tujuannya apa)
3. Format (tabel, poin, 1 paragraf, dll.)

Coba tes hari ini di Gemini atau ChatGPT, lalu balik lagi ke sini dan kasih tahu bedanya 👇

#PromptAI #TipsChatGPT #TipsGemini #AIPraktis #KerjaCerdas
"@
  },
  @{
    title      = "3 Data yang Jangan Pernah Dimasukkan ke ChatGPT atau Gemini"
    scheduleAt = "2026-12-25T19:00:00+07:00"
    url        = "$RAW_BASE/reels_ig4_data_aman/out/reels_ig4_data_aman-720p.mp4"
    desc       = @"
Pakai AI itu bikin kerjaan cepat, tapi jangan sampai kecolongan soal privasi data.

Aturan simpelnya:
✅ Kasih AI strukturnya, contoh dummy, atau minta buatkan rumus/template.
❌ Jangan upload NIK, password, atau data sensitif asli ke AI publik.

Bagikan ke rekan kerjamu biar sama-sama aman pakai AI 👍

#KeamananData #TipsAI #LiterasiDigital #ChatGPTIndonesia #GeminiAI
"@
  },
  @{
    title      = "Paket Gratis Template Google Sheets + 10 Prompt AI"
    scheduleAt = "2026-12-28T19:00:00+07:00"
    url        = "$RAW_BASE/reels_ig5_paket_gratis/out/reels_ig5_paket_gratis-720p.mp4"
    desc       = @"
Biar kerjaan minggu depan nggak habis cuma buat urusan administrasi berulang, saya siapkan 1 paket gratis:

✅ 1 Template Google Sheets siap pakai
✅ 10 Prompt AI harian (buat admin, guru, & UMKM)

Cara ambilnya gampang banget:
1. Follow akun ini
2. Komen "MAU" di bawah

Nanti link aksesnya langsung saya kirim lewat DM ya 👇

#TemplateGratis #PromptAI #GoogleSheets #AIPraktis #KerjaEfisien
"@
  }
)

foreach ($r in $reels) {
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
        url             = $r.url
      }
    )
    accountId   = $IG_ID
    scheduleAt  = $r.scheduleAt
  } | ConvertTo-Json -Depth 6
  $res = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule" -Method Post -Headers $headers -Body ([System.Text.Encoding]::UTF8.GetBytes($payload))
  Write-Output "[SCHEDULED] $($r.title) at $($r.scheduleAt)"
}
Write-Output "ALL_REELS_SCHEDULED"
