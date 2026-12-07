# Segurança e validação local

Base da revisão: `25325c459dbba7e3519099dd46cc6a3256cf3ce0`.

## Proteções aplicadas

- Dependências npm e Python travadas em `package-lock.json` e `requirements.lock`, com integridade e hashes. A instalação Python recusa builds locais; a instalação npm não executa scripts de pacotes.
- Skills complementares não são instaladas pelo setup. O README não instrui agentes a executar instalações silenciosas.
- GSAP 3.13.0 incluído nos templates, sem JavaScript de CDN. Proveniência e hash em `THIRD_PARTY.md`.
- Mídias, transcrições e saídas de trabalho protegidas pelo `.gitignore`.
- Modelos Whisper limitados a cinco nomes e fixados por commit.
- Telemetria do HyperFrames desligada nos comandos de instalação e indicada nas instruções de uso, sem mudar a configuração global.
- Corte com FFmpeg compatível com a opção de filtro atual e versões anteriores; áudio sem normalização usa `anull`.
- Legendas acima do cartão de capítulo, evitando ocultação no render.

## Gates executados em macOS

- `./scripts/setup.sh`: passou na primeira execução e na repetição.
- `npm audit --package-lock-only --audit-level=low`: 0 alertas na data da validação.
- Consulta OSV dos 23 pacotes Python travados: 0 alertas na data da validação.
- `uv pip check --python .venv/bin/python`: 23 pacotes compatíveis.
- `python3 -m unittest discover -s tests -v`: teste sintético de cortes, áudio, legendas, HTML local e recorte vertical passou.
- `bash -n scripts/setup.sh`, análise sintática dos scripts Python e `git diff --check`: passaram.
- Vídeo sintético com fala gerada localmente: transcrição Whisper `tiny` fixada por commit, auditoria de cortes, corte e legenda passaram.
- `hyperframes check`: passou com 0 erros após corrigir a sobreposição da legenda.
- `hyperframes snapshot`: cinco quadros inspecionados.
- `hyperframes render`: MP4 de 4,53 s, H.264 1920×1080 e AAC. Decodificação completa com FFmpeg passou.

## Limites

O teste integrado foi feito apenas em macOS, com vídeo sintético e o modelo `tiny`. Windows, Linux, os outros quatro modelos Whisper e as seis skills externas não foram executados. Alertas de vulnerabilidade podem surgir depois desta data. Não há garantia de segurança para arquivos de vídeo arbitrários processados pelos decodificadores externos.
