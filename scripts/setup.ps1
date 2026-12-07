param(
    [switch]$WithExtraSkills
)

$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $root
$env:HYPERFRAMES_NO_TELEMETRY = "1"

if ($WithExtraSkills) {
    throw "Skills externas devem ser revisadas e instaladas separadamente."
}

foreach ($name in @("ffmpeg", "ffprobe", "node", "npm", "uv")) {
    if (-not (Get-Command $name -ErrorAction SilentlyContinue)) {
        throw "Pré-requisito ausente: $name"
    }
}

Write-Host "Instalando dependências fixadas neste repositório..."
uv venv --allow-existing --python 3.12 .venv
if ($LASTEXITCODE -ne 0) { throw "Falha ao criar .venv" }
.\.venv\Scripts\python.exe -c 'import sys; assert sys.version_info[:2] == (3, 12), "Python 3.12 necessario"'
if ($LASTEXITCODE -ne 0) { throw "A .venv existente nao usa Python 3.12" }
uv pip sync --python .venv\Scripts\python.exe --require-hashes --no-build requirements.lock
if ($LASTEXITCODE -ne 0) { throw "Falha ao instalar dependências Python" }
npm audit --package-lock-only --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "A auditoria npm encontrou alertas" }
npm ci --ignore-scripts --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { throw "Falha ao instalar HyperFrames" }

Write-Host "Validando ferramentas locais..."
.\.venv\Scripts\python.exe -c 'import faster_whisper; print("faster-whisper OK")'
if ($LASTEXITCODE -ne 0) { throw "Falha ao importar faster-whisper" }
.\node_modules\.bin\hyperframes.cmd --version
if ($LASTEXITCODE -ne 0) { throw "Falha ao iniciar HyperFrames" }
Write-Host "Ambiente pronto. Skills complementares não foram instaladas."
