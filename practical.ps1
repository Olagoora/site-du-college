param(
    [Parameter(Position = 0)]
    [string]$Command,
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$CommandArguments
)

$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($Command) -or $Command -in @('--help', '-h', 'help')) {
    Write-Host 'Utilisation : practical <commande> [arguments]' -ForegroundColor Cyan
    Write-Host '  practical create "application/page.html"'
    Write-Host '  practical create "*" --html    Creer SCSS et TS depuis les templates HTML existants'
    Write-Host '  practical scss | ts | all | git | runserver'
    Write-Host '  practical --config --change    Redemander et enregistrer toute la configuration'
    return
}

$Command = $Command.TrimStart('-').ToLowerInvariant()
$ToolNames = @('create', 'scss', 'ts', 'all', 'git', 'runserver', 'configure')
if ($Command -eq 'config') {
    $Command = 'configure'
    if ($CommandArguments -contains '--change' -or $CommandArguments -contains 'change') {
        $CommandArguments = @('-ChangeAll')
    }
} elseif ($Command -eq 'change') {
    $Command = 'configure'
    $CommandArguments = @('-ChangeAll')
}

if ($Command -notin $ToolNames) { throw "Commande practical inconnue : $Command. Utilise practical --help." }

$ProjectRoot = $PSScriptRoot
$PreferredDirectories = @(
    $ProjectRoot,
    (Join-Path $ProjectRoot 'practical'),
    (Join-Path $ProjectRoot 'tools\practical'),
    (Join-Path $ProjectRoot 'scripts\practical')
)
$ToolScript = $null
foreach ($Directory in $PreferredDirectories) {
    $Candidate = Join-Path $Directory "$Command.ps1"
    if (Test-Path -LiteralPath $Candidate -PathType Leaf) { $ToolScript = $Candidate; break }
}

if (-not $ToolScript) {
    $SkipDirectoryNames = @('.git', 'node_modules', 'env', 'venv', '.venv', 'dist', 'build')
    $Pending = [System.Collections.Generic.Stack[string]]::new()
    $Pending.Push($ProjectRoot)
    while ($Pending.Count -gt 0 -and -not $ToolScript) {
        $Directory = $Pending.Pop()
        $Candidate = Join-Path $Directory "$Command.ps1"
        if (Test-Path -LiteralPath $Candidate -PathType Leaf) { $ToolScript = $Candidate; break }
        foreach ($Child in Get-ChildItem -LiteralPath $Directory -Directory -Force -ErrorAction SilentlyContinue) {
            if ($Child.Name -notin $SkipDirectoryNames) { $Pending.Push($Child.FullName) }
        }
    }
}

if (-not $ToolScript) { throw "Le script '$Command.ps1' est introuvable sous $ProjectRoot." }
if ($CommandArguments -contains '--change') { $CommandArguments = @('-ChangeAll') }
if ($Command -eq 'create') {
    $CommandArguments = @($CommandArguments | ForEach-Object {
        if ($_ -match '^--([A-Za-z][A-Za-z0-9-]*)$') { "-$($Matches[1])" } else { $_ }
    })
}
& $ToolScript @CommandArguments
