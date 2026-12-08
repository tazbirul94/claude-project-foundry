# One-time project-local setup. Daily work uses Claude slash commands.
param(
    [Parameter(Mandatory = $true)][string]$Target,
    [switch]$Apply,
    [switch]$Hooks,
    [string[]]$Profiles
)
$ErrorActionPreference = "Stop"
$FoundryPython = $null
foreach ($FoundryCandidate in @("python3", "python")) {
    $FoundryCommand = Get-Command $FoundryCandidate -ErrorAction SilentlyContinue
    if ($FoundryCommand) {
        & $FoundryCommand.Source -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" *> $null
        if ($LASTEXITCODE -eq 0) {
            $FoundryPython = $FoundryCommand.Source
            break
        }
    }
}
if (-not $FoundryPython) {
    throw "Foundry requires Python 3.10+ as its internal runtime. Install it, then retry setup."
}
$FoundryArguments = @((Join-Path $PSScriptRoot "scripts/foundry.py"), "setup", "--target", $Target)
if ($Apply) { $FoundryArguments += "--apply" }
if ($Hooks) { $FoundryArguments += "--hooks" }
if ($PSBoundParameters.ContainsKey("Profiles")) { $FoundryArguments += "--profiles"; $FoundryArguments += $Profiles }
& $FoundryPython @FoundryArguments
exit $LASTEXITCODE
