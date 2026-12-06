# setup.ps1 — Instalador Windows (PowerShell) para Antigravity Video Editor v2
# Uso:
#   .\scripts\setup.ps1
#   .\scripts\setup.ps1 -WithExtraSkills

param(
    [switch]$WithExtraSkills
)

$ErrorActionPreference = "Stop"

Write-Host "=== Antigravity Video Editor v2 — Setup Windows (100% Local e Gratis) ===" -ForegroundColor Cyan

function Check-Command {
    param([string]$Name, [string]$WingetId)
    if (Get-Command $Name -ErrorAction SilentlyContinue) {
        Write-Host "[OK] $Name encontrado" -ForegroundColor Green
        return $true
    } else {
        Write-Host "[!] $Name nao encontrado." -ForegroundColor Yellow
        if ($WingetId -and (Get-Command winget -ErrorAction SilentlyContinue)) {
            Write-Host "    Dica: instale com -> winget install -e --id $WingetId" -ForegroundColor DarkGray
        }
        return $false
    }
}

$okFfmpeg = Check-Command "ffmpeg" "Gyan.FFmpeg"
$okFfprobe = Check-Command "ffprobe" "Gyan.FFmpeg"
$okNode = Check-Command "node" "OpenJS.NodeJS.LTS"
$okNpx = Check-Command "npx" "OpenJS.NodeJS.LTS"

if (-not ($okFfmpeg -and $okFfprobe -and $okNode -and $okNpx)) {
    Write-Host ""
    Write-Host "Instale os pre-requisitos acima, reabra o terminal e rode .\scripts\setup.ps1 novamente." -ForegroundColor Red
    exit 1
}

Write-Host ""
if (Get-Command uv -ErrorAction SilentlyContinue) {
    Write-Host "Configurando .venv com uv (Python 3.12 + faster-whisper)..." -ForegroundColor Cyan
    uv venv --python 3.12 .venv
    uv pip install --python .venv\Scripts\python.exe faster-whisper
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    Write-Host "Configurando .venv com python + pip..." -ForegroundColor Cyan
    python -m venv .venv
    .\.venv\Scripts\pip.exe install --upgrade pip faster-whisper
} else {
    Write-Host "[X] Nem 'uv' nem 'python' encontrados. Instale o uv com: winget install -e --id astral-sh.uv" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Verificando HyperFrames CLI..." -ForegroundColor Cyan
npx --yes hyperframes --version

if ($WithExtraSkills) {
    Write-Host ""
    Write-Host "Instalando skills complementares via npx skills add..." -ForegroundColor Cyan
    npx --yes skills add bradautomates/claude-video -y
    npx --yes skills add AustinZ21/cinematic-skills -y
    npx --yes skills add JuneYaooo/rea-video -y
    npx --yes skills add CloudAI-X/threejs-skills -y
    npx --yes skills add matt-j-penny/storyboard -y
    npx --yes skills add matt-j-penny/rough-cut -y
} else {
    Write-Host ""
    Write-Host "Opcional — para instalar as skills complementares:" -ForegroundColor DarkGray
    Write-Host "  .\scripts\setup.ps1 -WithExtraSkills" -ForegroundColor DarkGray
}

Write-Host ""
Write-Host "Tudo pronto! Coloque seus brutos em projects\<nome>\raw\ e peca ao agente para editar." -ForegroundColor Green
