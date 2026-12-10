# nc.ps1 - Chay G2, G3.1, G3.2 (Claude lam, ChatGPT review, tu align). Dung dung cong de duyet bang -To.
# 1) Toi G2:     .\nc.ps1 -Post S7 -Angle A02 -To g2
# 2) Toi G3.1:   .\nc.ps1 -Post S7 -From g3 -To g3.1 -Dir out\S7-xxxx
# 3) Toi G3.2:   .\nc.ps1 -Post S7 -From g3.2 -Dir out\S7-xxxx
# Khong co -To thi chay mot mach toi G3.2
param(
  [Parameter(Mandatory = $true)][string]$Post,
  [string]$Angle = '',
  [int]$MaxRevisions = 4,
  [string]$From = 'g1',
  [string]$To = 'g3.2',
  [string]$Dir = ''
)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
Set-Location (Join-Path $HOME 'nc-pilot')
if (-not (Test-Path 'node_modules')) { Write-Host 'Cai thu vien lan dau (khoang 1 phut)...'; npm install --no-audit --no-fund }
$a = @('nc-flow.mjs', '--post', $Post, '--max-rev', $MaxRevisions, '--from', $From, '--to', $To)
if ($Angle) { $a += @('--angle', $Angle) }
if ($Dir) { $a += @('--dir', $Dir) }
node @a
