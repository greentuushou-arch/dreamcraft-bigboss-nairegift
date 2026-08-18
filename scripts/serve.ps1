# Local preview server for this project.
# Usage: powershell -ExecutionPolicy Bypass -File scripts\serve.ps1
$Port = 8781
Set-Location (Split-Path -Parent $PSScriptRoot)
python -m http.server $Port
