# Download sample files from SampleFile.com
# Usage: .\powershell-download.ps1 -Format pdf
# Requires: PowerShell 7+

param(
    [string]$Format = "pdf",
    [string]$Category = "",
    [string]$UseCase = "",
    [string]$OutFile = ""
)

$base = "https://samplefile.com/samples/api"

# Build query string
$params = @()
if ($Format)   { $params += "format=$Format" }
if ($Category) { $params += "category=$Category" }
if ($UseCase)  { $params += "use_case=$UseCase" }
$query = if ($params) { "?" + ($params -join "&") } else { "" }

# Fetch metadata
$meta = Invoke-RestMethod -Uri "$base/random$query"
Write-Host "name:   $($meta.name)"
Write-Host "size:   $($meta.size_human)"
Write-Host "mime:   $($meta.mime_type)"
Write-Host "sha256: $($meta.sha256)"

# Download
$dest = if ($OutFile) { $OutFile } else { $meta.name }
Invoke-WebRequest -Uri $meta.download_url -OutFile $dest

# Verify SHA256
$actual = (Get-FileHash -Algorithm SHA256 -Path $dest).Hash.ToLower()
if ($actual -ne $meta.sha256) {
    Write-Error "SHA256 mismatch: expected $($meta.sha256), got $actual"
    exit 1
}
Write-Host "saved:  $dest"
Write-Host "✓ SHA256 verified"
