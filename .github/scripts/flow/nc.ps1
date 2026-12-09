# nc.ps1 - Chay G1..G4 (Claude lam, ChatGPT review, tu align). Vi du:  .\nc.ps1 -Post S7 -Angle A02
# Tiep tuc tu G3 voi bang G2 co san:  .\nc.ps1 -Post S7 -From g3 -Dir out\S7-xxxx
param(
  [Parameter(Mandatory = $true)][string]$Post,
  [string]$Angle = '',
  [int]$MaxRevisions = 4,
  [string]$From = 'g1',
  [string]$Dir = ''
)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
Set-Location (Join-Path $HOME 'nc-pilot')
if (-not (Test-Path 'node_modules')) { Write-Host 'Cai thu vien lan dau (khoang 1 phut)...'; npm install --no-audit --no-fund }
$a = @('nc-flow.mjs', '--post', $Post, '--max-rev', $MaxRevisions, '--from', $From)
if ($Angle) { $a += @('--angle', $Angle) }
if ($Dir) { $a += @('--dir', $Dir) }
node @a
