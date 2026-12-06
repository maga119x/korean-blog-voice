# Link skills/korean-blog-voice into local agent skill folders (directory junctions).
# Usage: powershell -ExecutionPolicy Bypass -File scripts\install.ps1 [-Force]
param([switch]$Force)
$ErrorActionPreference = "Stop"
$src = (Resolve-Path (Join-Path $PSScriptRoot "..\skills\korean-blog-voice")).Path
foreach ($root in @("$HOME\.claude\skills", "$HOME\.codex\skills", "$HOME\.agents\skills")) {
  if (-not (Test-Path $root)) { continue }
  $dst = Join-Path $root "korean-blog-voice"
  if (Test-Path $dst) {
    $item = Get-Item $dst -Force
    if ($item.LinkType -and $item.Target -contains $src) { "already linked: $dst"; continue }
    if (-not $Force) { "skip (exists, use -Force to replace): $dst"; continue }
    if ($item.LinkType) { $item.Delete() } else { Remove-Item -Recurse -Force $dst }
  }
  New-Item -ItemType Junction -Path $dst -Target $src | Out-Null
  "linked: $dst -> $src"
}
