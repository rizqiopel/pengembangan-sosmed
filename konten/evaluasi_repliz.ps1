# Skrip Diagnostik Read-Only: Evaluasi Konten Tayang & Cek Slot Repliz
# Jalankan wajib sebelum menyusun rencana / draf batch 3-hari baru:
#   powershell -ExecutionPolicy Bypass -File .\konten\evaluasi_repliz.ps1

$ErrorActionPreference = "Stop"
$rootDir = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$envPath = Join-Path $rootDir ".env"

if (-not (Test-Path $envPath)) {
    Write-Error "File .env tidak ditemukan di $envPath"
    exit 1
}

$envMap = @{}
Get-Content $envPath | ForEach-Object {
    if ($_ -match '^\s*([^#=]+)=(.*)$') {
        $envMap[$matches[1].Trim()] = $matches[2].Trim().Trim('"').Trim("'")
    }
}

$pair = "$($envMap['REPLIZ_ACCESS_KEY']):$($envMap['REPLIZ_SECRET_KEY'])"
$auth = [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes($pair))
$headers = @{ Authorization = "Basic $auth" }
$wib = [TimeZoneInfo]::FindSystemTimeZoneById("SE Asia Standard Time")
$targetAccountIds = @(
    "69c2bd275f0c5e58b4988bce", # IG @elekngganteng
    "69b442dacb039db7d7d9cb47", # Threads @elekngganteng
    "6b214b6dbef403667570f821"  # LinkedIn Ahmad Syarifuddin
)

Write-Host "=========================================================="
Write-Host " 1. RINGKASAN STATISTIK INSTAGRAM (@elekngganteng)"
Write-Host "=========================================================="
$igStat = Invoke-RestMethod -Uri "https://api.repliz.com/public/account/69c2bd275f0c5e58b4988bce/statistic" -Headers $headers -Method Get -TimeoutSec 25
Write-Host ("Followers: {0} | Media: {1} | 30d Reach: {2} | Views: {3} | Likes: {4} | Saves: {5} | Shares: {6} | LinkTaps: {7}" -f `
    $igStat.followersCount, $igStat.mediaCount, $igStat.reach, $igStat.views, $igStat.likes, $igStat.saves, $igStat.shares, $igStat.profileLinksTaps)
Write-Host "--- Reach Harian IG (10 Hari Terakhir) ---"
$igStat.metrics | Select-Object -Last 10 | ForEach-Object {
    Write-Host ("  {0} : {1} reach" -f $_.date.Substring(0, 10), $_.reach)
}

Write-Host "`n=========================================================="
Write-Host " 2. RINGKASAN STATISTIK THREADS (@elekngganteng)"
Write-Host "=========================================================="
$thStat = Invoke-RestMethod -Uri "https://api.repliz.com/public/account/69b442dacb039db7d7d9cb47/statistic" -Headers $headers -Method Get -TimeoutSec 25
Write-Host ("Followers: {0} | 30d Views: {1} | Likes: {2} | Replies: {3} | Reposts: {4}" -f `
    $thStat.followersCount, $thStat.views.total, $thStat.likes, $thStat.replies, $thStat.reposts)
Write-Host "--- Views Harian Threads (10 Hari Terakhir) ---"
$thStat.views.graphs | Select-Object -Last 10 | ForEach-Object {
    Write-Host ("  {0} : {1} views" -f $_.date.Substring(0, 10), $_.value)
}
if ($thStat.clicks -and $thStat.clicks.urls) {
    Write-Host "--- Top Klik Link Threads ---"
    $thStat.clicks.urls | Where-Object { $_.value -gt 0 } | Sort-Object value -Descending | ForEach-Object {
        Write-Host ("  {0} klik -> {1}" -f $_.value, $_.url)
    }
}

Write-Host "`n=========================================================="
Write-Host " 3. KOMENTAR MASUK TERBARU (3 AKUN FOKUS)"
Write-Host "=========================================================="
$comments = Invoke-RestMethod -Uri "https://api.repliz.com/public/comment?page=1&limit=40" -Headers $headers -Method Get -TimeoutSec 25
$filteredComments = $comments.docs | Where-Object { $targetAccountIds -contains $_.account._id -or $targetAccountIds -contains $_.accountId }
$filteredComments | Select-Object -First 15 | ForEach-Object {
    $txt = ($_.comment.text -replace '\s+', ' ')
    if ($txt.Length -gt 110) { $txt = $txt.Substring(0, 110) + "..." }
    Write-Host ("[{0}] ({1} | {2}) @{3}: {4}" -f $_.content.createdAt.Substring(0, 10), $_.account.type, $_.status, $_.comment.owner.name, $txt)
}

Write-Host "`n=========================================================="
Write-Host " 4. ANTREAN JADWAL REPLIZ (PENDING — CEK KUOTA & MADRA)"
Write-Host "=========================================================="
$allPending = @()
for ($p = 1; $p -le 4; $p++) {
    $sc = Invoke-RestMethod -Uri "https://api.repliz.com/public/schedule?page=$p&limit=40" -Headers $headers -Method Get -TimeoutSec 25
    $docs = if ($sc.docs) { $sc.docs } else { $sc }
    if (-not $docs -or $docs.Count -eq 0) { break }
    $allPending += ($docs | Where-Object { $_.status -eq "pending" -and ($targetAccountIds -contains $_.account._id -or $targetAccountIds -contains $_.accountId) })
}

$allPending | Sort-Object scheduleAt | ForEach-Object {
    $utc = [DateTime]::Parse($_.scheduleAt).ToUniversalTime()
    $local = [TimeZoneInfo]::ConvertTimeFromUtc($utc, $wib)
    $isMadra = if ($_.description -match "MADRA") { "[MADRA]" } else { "[NON-MADRA]" }
    $desc = ($_.description -replace '\s+', ' ')
    if ($desc.Length -gt 55) { $desc = $desc.Substring(0, 55) + "..." }
    Write-Host ("{0} WIB | {1,-11} | {2,-9} | {3,-5} | id={4} | {5}" -f `
        $local.ToString("ddd dd-MMM HH:mm"), $isMadra, $_.account.type, $_.type, $_._id, $desc)
}
