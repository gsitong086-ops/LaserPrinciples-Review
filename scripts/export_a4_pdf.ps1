# Export A4 review DOCX to PDF via Word COM.
# Resolve files by wildcard (ASCII only) to avoid PS 5.1 ANSI/UTF-8 mojibake on Chinese names.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$outDir = Join-Path $root 'output'
$docx = Get-ChildItem $outDir -Filter '*.docx' | Where-Object { $_.Name -like '*A4*' } | Select-Object -First 1
if (-not $docx) { throw 'A4 docx not found' }
$pdfName = [IO.Path]::GetFileNameWithoutExtension($docx.Name) + '.pdf'
$pdf = Join-Path $outDir $pdfName

$stageDir = 'C:\temp\wtest'
New-Item -ItemType Directory -Force $stageDir | Out-Null
$stageDocx = Join-Path $stageDir 'a4.docx'
$stagePdf  = Join-Path $stageDir 'a4.pdf'
Copy-Item $docx.FullName $stageDocx -Force

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$doc = $word.Documents.Open($stageDocx, $false, $true)
$doc.ExportAsFixedFormat($stagePdf, 17)
$pages = $doc.ComputeStatistics(2)
$doc.Close($false)
# Copy PDF back before quitting Word (Quit RPC can be flaky).
Copy-Item $stagePdf $pdf -Force
try { $word.Quit() } catch { }
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null

Write-Output ("PDF pages: " + $pages)
Write-Output $pdf
