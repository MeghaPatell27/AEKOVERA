param(
    [string]$EnvFile = ".env"
)

if (-Not (Test-Path $EnvFile)) {
    Write-Error "Env file '$EnvFile' not found."
    exit 1
}

Get-Content $EnvFile | ForEach-Object {
    $_ = $_.Trim()
    if ($_.Length -eq 0) { return }
    if ($_.StartsWith("#")) { return }
    if ($_ -notmatch "^\s*([^=]+)=(.*)$") { return }
    $name = $matches[1].Trim()
    $value = $matches[2].Trim(' "')
    # Set in current session
    Set-Item -Path "Env:\$name" -Value $value
}

Write-Output "Loaded environment variables from $EnvFile into current PowerShell session."
