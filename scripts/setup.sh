#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
export HYPERFRAMES_NO_TELEMETRY=1

if (($#)); then
  echo "Opção não suportada: $*. Skills externas devem ser revisadas e instaladas separadamente." >&2
  exit 2
fi

for cmd in ffmpeg ffprobe node npm uv; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "Pré-requisito ausente: $cmd" >&2
    exit 1
  fi
done

echo "Instalando dependências fixadas neste repositório..."
uv venv --allow-existing --python 3.12 .venv
.venv/bin/python -c 'import sys; assert sys.version_info[:2] == (3, 12), "Python 3.12 necessário"'
uv pip sync --python .venv/bin/python --require-hashes --no-build requirements.lock
npm audit --package-lock-only --audit-level=low
npm ci --ignore-scripts --no-audit --no-fund

echo "Validando ferramentas locais..."
.venv/bin/python -c 'import faster_whisper; print("faster-whisper OK")'
./node_modules/.bin/hyperframes --version
echo "Ambiente pronto. Skills complementares não foram instaladas."
