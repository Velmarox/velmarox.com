# Renders every page here to a PNG at 2x with headless Edge: <name>.html -> out/<name>.png.
# Each page sets its height in its <style>; the window is 760 wide.
$here = $PSScriptRoot
$out = Join-Path $here 'out'
New-Item -ItemType Directory -Force $out | Out-Null
$edge = @("${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe", "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
foreach ($f in Get-ChildItem $here -Filter *.html) {
  $h = [regex]::Match((Get-Content $f.FullName -Raw), 'height:(\d+)px').Groups[1].Value
  $png = Join-Path $out ($f.BaseName + '.png')
  $url = 'file:///' + ($f.FullName -replace '\\', '/')
  $p = Start-Process $edge -ArgumentList @('--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
    "--window-size=760,$h", '--virtual-time-budget=3000', "--screenshot=`"$png`"", "`"$url`"") -PassThru -WindowStyle Hidden
  $p.WaitForExit(40000) | Out-Null
  "$($f.BaseName).png  $(if (Test-Path $png) { 'ok' } else { 'MISSING' })"
}
