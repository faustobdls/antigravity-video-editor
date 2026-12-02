---
name: video-editor-method
description: Método completo de edição de vídeos 100% local e gratuito (FFmpeg + faster-whisper + HyperFrames) compatível com Mac, Windows e Linux. Use quando o usuário pedir para editar uma aula, vídeo longo horizontal (16:9), vídeo curto vertical (9:16), cortar silêncios/erros de fala, adicionar zooms/motions, trilha/SFX com mixagem automática ou legendas opcionais.
---

# Método Antigravity Video Editor (100% Local e Grátis)

Esta skill orquestra a edição completa de vídeos — de gravações brutas de aulas e YouTube (16:9) até cortes verticais (9:16) — combinando **FFmpeg**, **faster-whisper local** e **HyperFrames**.

> **Compatibilidade Mac / Linux / Windows:**
> - **Python do ambiente local (`$PY`):**
>   - Mac/Linux: `.venv/bin/python`
>   - Windows (PowerShell): `.venv\Scripts\python.exe`
> - **Localização dos scripts e templates:** use os arquivos na pasta `scripts/` e `templates/` do repositório (ou dentro do diretório desta própria skill caso instalada via `npx skills add`).
> - Se o `.venv` ainda não existir no workspace do usuário, rode `./scripts/setup.sh` (Mac/Linux) ou `.\scripts\setup.ps1` (Windows) — ou crie rapidamente com `uv venv --python 3.12 .venv && uv pip install --python <PY> faster-whisper`.

---

## Antes de começar

1. Leia o guia de estilo do canal (`brand/channel-style.md` no workspace, ou `references/channel-style.md` dentro desta skill) para respeitar paleta, ritmo de corte, regras de zoom, legendas e mixagem.
2. Confirme com o usuário (se ainda não tiver sido informado):
   - **Arquivo bruto** (ex: `projects/<nome>/raw/video.mp4`)
   - **Formato:** `16:9` (longo/YouTube/aula), `9:16` (curto/Shorts/Reels) ou **ambos** (editar longo + extrair cortes verticais)
   - **Legendas na tela:** `sim` (*burned-in*), `apenas .srt` (para CC no YouTube) ou `não`
   - **Música de fundo / SFX:** usar arquivo fornecido pelo usuário ou deixar apenas voz limpa normalizada

---

## Pipeline em 5 Etapas

### Etapa 1 — Transcrição Local e Mapa de Silêncios
Rode o script de transcrição 100% local (substitua `<PY>` por `.venv/bin/python` no Mac/Linux ou `.venv\Scripts\python.exe` no Windows):

```bash
<PY> scripts/transcribe.py \
  --input "projects/<nome>/raw/<video>.mp4" \
  --output-dir "projects/<nome>/work" \
  --model small \
  --language pt
```
*(Use `--model medium` para máxima precisão em aulas longas com termos técnicos, ou `--model small` para velocidade.)*

Saídas em `projects/<nome>/work/`:
- `media_info.json` (resolução, fps, duração)
- `transcript_raw.json` (timestamps palavra-por-palavra + silêncios)
- `transcript_readable.md` (leitura fácil com pausas marcadas)
- `cuts_auto.json` (rascunho removendo apenas silêncios)

---

### Etapa 2 — Decupagem Inteligente (Remover Erros de Fala e Repetições)
1. Leia `projects/<nome>/work/transcript_readable.md` e `cuts_auto.json`.
2. Identifique:
   - **Silêncios longos** e pausas desnecessárias
   - **Erros de fala, gaguejos e frases abortadas** (quando o apresentador erra e recomeça — mantenha sempre o último take bom!)
   - **Vícios isolados** ("ééé...", "humm...") entre frases
3. Crie `projects/<nome>/work/cuts.json` no mesmo formato de `cuts_auto.json`, contendo apenas os trechos bons em `"keep"` e um resumo em `"removed_notes"`.
4. *(Opcional)* Mostre ao usuário um resumo rápido (ex: *"Cortei 14 pausas e 3 regravações; caiu de 12m40s para 09m15s"*) antes de seguir se ele quiser revisar.

---

### Etapa 3 — Corte Limpo + Áudio Normalizado + Legendas Sincronizadas (FFmpeg)
Aplique o `cuts.json` no vídeo bruto:
```bash
<PY> scripts/apply_cuts.py \
  --input "projects/<nome>/raw/<video>.mp4" \
  --cuts "projects/<nome>/work/cuts.json" \
  --transcript "projects/<nome>/work/transcript_raw.json" \
  --output-dir "projects/<nome>/work"
```
Saídas geradas:
- `base_cut.mp4` (cortes limpos, micro-fades sem estalo, voz normalizada em `-14 LUFS`)
- `transcript_synced.json` (palavras ressincronizadas na nova timeline)
- `captions.srt` (pronto para YouTube CC)
- `captions_groups.json` (blocos curtos prontos para legendas animadas)

#### Para extrair Cortes Verticais (9:16) de um Vídeo Longo:
Escolha os melhores trechos em `transcript_synced.json` (gancho forte + ideia completa de 30–60s) e rode:
```bash
<PY> scripts/reframe.py \
  --input "projects/<nome>/work/base_cut.mp4" \
  --transcript "projects/<nome>/work/transcript_synced.json" \
  --output-dir "projects/<nome>/work/short-01" \
  --start <inicio_s> --end <fim_s> --focus-x 0.5
```

---

### Etapa 4 — Acabamento Visual, Zooms, Legendas e Mixagem (HyperFrames)
Leia as skills `/hyperframes`, `/hyperframes-core`, `/hyperframes-keyframes` e `/hyperframes-audio` conforme a necessidade:

1. Crie a pasta da composição em `projects/<nome>/hf-16x9/` (ou `hf-9x16/`) copiando o template correspondente (`templates/youtube-16x9/` ou `templates/shorts-9x16/`).
2. Copie `base_cut.mp4` para `assets/base_cut.mp4` (ou `short_base.mp4` em `assets/short_base.mp4`).
3. Ajuste `data-duration` no `#root` e no `<video>` para a duração exata de `transcript_synced.json`.
4. **Zooms / Punch-ins e Motions:**
   - Adicione zooms sutis em `#camera-stage` (`1.00 → 1.12`) nos momentos de ênfase identificados na transcrição (usando GSAP em `window.__timelines`).
   - Adicione lower-thirds nas viradas de tópico e cards/listas quando o apresentador enumerar passos.
   - Consulte `/hyperframes-registry` antes de construir gráficos ou efeitos visuais do zero.
5. **Legendas na tela (quando o usuário pedir `burned-in`):**
   ```bash
   <PY> scripts/inject_captions.py \
     --captions "projects/<nome>/work/captions_groups.json" \
     --html "projects/<nome>/hf-16x9/index.html"
   ```
6. **Música de fundo (BGM), SFX e Mixagem:**
   - Coloque músicas/SFX em `assets/`.
   - Todo `<audio>` deve ter um `id` único.
   - Use `/hyperframes-audio` (`data-fx-carve` / `data-fx-chain` / `data-automation`) para aplicar **Voiceover Carve / Ducking** automático da música sob a voz.

---

### Etapa 5 — Validação, Preview Visual e Render Final
1. Valide o contrato do HyperFrames:
   ```bash
   npx --yes hyperframes check projects/<nome>/hf-16x9 --json
   ```
   Corrija qualquer erro reportado antes de prosseguir.
2. Abra o preview interativo (funciona como a interface visual do método, sem precisar manter UI própria):
   ```bash
   npx --yes hyperframes preview projects/<nome>/hf-16x9
   ```
3. Quando o usuário aprovar o preview (ou pedir render direto), gere o arquivo final:
   ```bash
   npx --yes hyperframes render projects/<nome>/hf-16x9 -o projects/<nome>/render/final.mp4
   ```

---

## Skills Complementares (Opcionais)
Use quando o projeto pedir recursos avançados:
- **`claude-video` (`/watch`):** para assistir/inspecionar visualmente o vídeo bruto ou revisar o render final.
- **`cinematic-skills` (`shot-director` / `still-to-film`):** para direção de câmera precisa ou transformar imagens estáticas em cenas com parallax 3D.
- **`rea-video`:** para fazer engenharia reversa de um vídeo de referência (`VIDEO.md`) e replicar o ritmo de edição.
- **`threejs-skills`:** para inserir gráficos ou cenas 3D em WebGL/WebGPU dentro do HyperFrames.
