<#
Export one slide of a PowerPoint file (a poster or a map) as a PNG and a screen-quality PDF.
Needs PowerPoint on Windows. The source file is opened read-only and never saved.

  powershell -File tools/export_slide.ps1 -File "projects/QM Poster.pptx" -Slide 1 -Out projects/arctic-urban-heat/poster
  # leave out shapes you may not publish (e.g. someone else's photo), by shape name:
  powershell -File tools/export_slide.ps1 -File deck.pptx -Slide 7 -Out projects/x/poster -Hide "Google Shape;187;p31"

Writes <Out>.png (Width px wide) and <Out>.pdf. Then make web JPGs with tools/project_images.py.
#>
param(
  [Parameter(Mandatory)] [string] $File,
  [Parameter(Mandatory)] [int] $Slide,
  [Parameter(Mandatory)] [string] $Out,
  [int] $Width = 4000,
  [string[]] $Hide = @(),
  [switch] $NoPdf
)
$ErrorActionPreference = 'Stop'
$File = (Resolve-Path $File).Path
if (-not [IO.Path]::IsPathRooted($Out)) { $Out = Join-Path (Get-Location) $Out }
$Out = [IO.Path]::GetFullPath($Out)
New-Item -ItemType Directory -Force (Split-Path $Out) | Out-Null

$pp = New-Object -ComObject PowerPoint.Application
try {
  $pres = $pp.Presentations.Open($File, $true, $false, $false)   # read-only, untitled, no window
  try {
    # Keep only the wanted slide (in memory; the file is never saved)
    for ($i = $pres.Slides.Count; $i -ge 1; $i--) { if ($i -ne $Slide) { $pres.Slides.Item($i).Delete() } }
    $s = $pres.Slides.Item(1)
    # powershell -File passes a list as one comma-separated string: split it here
    foreach ($name in ($Hide -join ',' -split ',(?=\S)' | Where-Object { $_ })) { $s.Shapes.Item($name.Trim()).Delete() }

    $h = [int]($Width * $pres.PageSetup.SlideHeight / $pres.PageSetup.SlideWidth)
    $s.Export("$Out.png", 'PNG', $Width, $h)
    if (-not $NoPdf) { $pres.SaveCopyAs("$Out.pdf", 32) }   # 32 = ppSaveAsPDF (a copy; the source stays untouched)
  } finally { $pres.Close() }
} finally { $pp.Quit() }
Get-Item "$Out.*" | ForEach-Object { "{0}  {1:N0} KB" -f $_.Name, ($_.Length / 1KB) }
