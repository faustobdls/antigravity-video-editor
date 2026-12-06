#!/usr/bin/env bash
set -euo pipefail

WITH_EXTRA_SKILLS=false
for arg in "$@"; do
  if [[ "$arg" == "--with-extra-skills" ]]; then
    WITH_EXTRA_SKILLS=true
  fi
done

echo "=== Antigravity Video Editor v2 — Setup Mac/Linux (100% Local e Grátis) ==="

check_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "❌ '$1' não encontrado. Instale antes de continuar."
    return 1
  else
    echo "✅ $1 encontrado: $(command -v "$1")"
  fi
}

check_cmd ffmpeg
check_cmd ffprobe
check_cmd node
check_cmd npx

if command -v uv >/dev/null 2>&1; then
  echo "📦 Configurando .venv com uv (Python 3.12 + faster-whisper)..."
  uv venv --python 3.12 .venv
  uv pip install --python .venv/bin/python faster-whisper
else
  check_cmd python3
  echo "📦 Configurando .venv com python3 + pip..."
  python3 -m venv .venv
  .venv/bin/pip install --upgrade pip faster-whisper
fi

echo ""
echo "🎬 Verificando HyperFrames CLI..."
npx --yes hyperframes --version

if [[ "$WITH_EXTRA_SKILLS" == "true" ]]; then
  echo ""
  echo "✨ Instalando skills complementares via npx skills add..."
  npx --yes skills add bradautomates/claude-video -y || true
  npx --yes skills add AustinZ21/cinematic-skills -y || true
  npx --yes skills add JuneYaooo/rea-video -y || true
  npx --yes skills add CloudAI-X/threejs-skills -y || true
  npx --yes skills add matt-j-penny/storyboard -y || true
  npx --yes skills add matt-j-penny/rough-cut -y || true
else
  echo ""
  echo "✨ Opcional — para instalar também as skills complementares:"
  echo "   ./scripts/setup.sh --with-extra-skills"
fi

echo ""
echo "✅ Tudo pronto! Coloque seus brutos em projects/<nome>/raw/ e peça ao agente para editar."
