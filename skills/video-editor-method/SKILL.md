---
name: video-editor-method
description: Método completo de edição de vídeos v2 100% local e gratuito (FFmpeg + faster-whisper + HyperFrames) compatível com Mac, Windows e Linux. Inspirado em linguagem real de vídeo (zero AI slop): câmera dinâmica em bolha circular, zooms reais em gatilho+resultado, capítulos curtos, tipografia cinética limpa, mixagem automática e legendas opcionais.
---

# Método Antigravity Video Editor v2 (100% Local e Grátis)

Esta skill orquestra a edição completa de vídeos — de gravações de aulas e YouTube (`16:9`, inclusive com **tela + câmera separadas**) até cortes verticais (`9:16`) — combinando **FFmpeg**, **faster-whisper local** e **HyperFrames**.

> **Compatibilidade Mac / Linux / Windows:**
> - **Python do ambiente local (`<PY>`):**
>   - Mac/Linux: `.venv/bin/python`
>   - Windows (PowerShell): `.venv\Scripts\python.exe`
> - **Localização dos arquivos:** use `scripts/`, `templates/` e `brand/` no repositório (ou dentro da pasta desta skill se instalada via `npx skills add`).
> - Se o `.venv` ainda não existir, rode `./scripts/setup.sh` (Mac/Linux) ou `.\scripts\setup.ps1` (Windows).

---

## Sistema de 3 Camadas (Qualidade sem copiar ninguém)

1. **Piso de Qualidade (fixo):** leia `brand/piso.md` (ou `references/piso.md`) antes de editar. Proíbe "AI slop" (caixinhas com eyebrow genérico, subtítulos redundantes, lower-thirds brigando com a barra do player, bolinha cortando o rosto).
2. **Estilo do Aluno (customizável):** leia `brand/channel-style.md` (ou `references/channel-style.md`). Traz 3 atmosferas neutras prontas (`Preto Cinema`, `Estúdio Claro`, `Carvão Quente`) que o aluno pode trocar livremente.
3. **Referência de Vídeo (opcional):** se o usuário mandar um print ou vídeo de referência (*"quero nesse ritmo"*), estude a referência primeiro (ou use `rea-video` / `claude-video`) e adapte o ritmo/estética mantendo o Piso.

---

## Antes de começar

Confirme com o usuário (se ainda não tiver sido informado):
- **Arquivos brutos:** 1 arquivo único (`projects/<nome>/raw/video.mp4`) **ou** gravação em 2 faixas (`screen.mp4` + `cam.mp4` — recomendado via OBS ou [OpenScreen](https://github.com/getopenscreen/openscreen))
- **Formato:** `16:9` (aula/YouTube), `9:16` (Shorts/Reels) ou **ambos**
- **Legendas:** `apenas .srt` (padrão 16:9), `burned-in` (padrão 9:16) ou `não`
- **Áudio:** apenas voz normalizada `-14 LUFS` (padrão para aulas) ou com BGM + ducking (`hyperframes-audio`)

---

## Pipeline em 5 Etapas

### Etapa 1 — Transcrição Local e Mapa de Silêncios
```bash
<PY> scripts/transcribe.py \
  --input "projects/<nome>/raw/<video_ou_screen>.mp4" \
  --output-dir "projects/<nome>/work" \
  --model medium \
  --language pt
```
*(Use `--model medium` como padrão para precisão máxima em PT-BR; `--model small` apenas em máquinas mais lentas ou testes rápidos.)*

---

### Etapa 2 — Decupagem Inteligente e Auditoria Obrigatória (Rough Cut)
1. **Leia frase por frase** `projects/<nome>/work/transcript_readable.md` inteiro (nunca pule blocos) e consulte `transcript_raw.json` nas fronteiras de palavra.
2. Remova:
   - *False starts*, frases repetidas ou parecidas, recomeços, autocorreções, interrupções e takes repetidos (mantenha sempre o último take completo e limpo)
   - Gaguejos e muletas isoladas (`ééé`, `hum`, `ahn`)
   - Silêncio com ação na tela (clicar/digitar/esperar carregar calado): o corte segue a fala
3. Salve `projects/<nome>/work/cuts.json` (lista `keep` + resumo `removed_notes`).
4. **Gate obrigatório — Audite `cuts.json` ANTES de renderizar o corte:**
   ```bash
   <PY> scripts/audit_cuts.py \
     --cuts "projects/<nome>/work/cuts.json" \
     --transcript "projects/<nome>/work/transcript_raw.json" \
     --max-silence 0.38 \
     --pad 0.09 \
     --auto-trim-silences
   ```
   - Revise **todos** os alertas de `[repeticao_frase]`, `[gaguejo]` e `[muleta]` reportados e limpe os que forem erro real em `cuts.json` antes de prosseguir!
   - A flag `--auto-trim-silences` já corta automaticamente todos os silêncios residuais ≥ `0.38s` dentro dos trechos mantidos, garantindo ritmo dinâmico (~`0.15s` de ar entre falas).
5. Aplique o `cuts.json` auditado via FFmpeg:
```bash
<PY> scripts/apply_cuts.py \
  --input "projects/<nome>/raw/<screen>.mp4" \
  --cuts "projects/<nome>/work/cuts.json" \
  --transcript "projects/<nome>/work/transcript_raw.json" \
  --output-dir "projects/<nome>/work"
```
6. **Se houver câmera separada (`cam.mp4`), aplique o MESMO `cuts.json` nela** (com `--no-normalize` e movendo a saída para `work/cam_cut.mp4`) para tela e câmera ficarem 100% sincronizadas!

#### Para extrair Cortes Verticais (`9:16`) de um Vídeo Longo:
```bash
<PY> scripts/reframe.py \
  --input "projects/<nome>/work/base_cut.mp4" \
  --transcript "projects/<nome>/work/transcript_synced.json" \
  --output-dir "projects/<nome>/work/short-01" \
  --start <inicio_s> --end <fim_s> --focus-x 0.5
```

---

### Etapa 3 — Planejamento Visual & Medição Real de Zooms (Antes de Renderizar)
1. Leia `transcript_synced.json` em blocos e defina o mapa de edição:
   - **Capítulos curtos (`2.1s`, corte seco):** apenas nas viradas reais de tópico (2–4 palavras, sem prefixos repetidos).
   - **Câmera dinâmica (quando houver `cam_cut.mp4`):**
     - Abertura e fechamento em **tela cheia** (olho no olho, punch-in sutil `1.0 → 1.07`)
     - Transição `expo.out` para **Bolha Circular Flutuante** (`circle(520px at 50% 50%)`, `scale: 0.30` — enquadramento aberto com cabeça + ombros, nunca zoom apertado no rosto!)
     - **Layout de Respiro** em falas longas (>15s) sem cliques na tela (tela em moldura à esquerda + bolinha maior à direita com respiro limpo entre os dois)
   - **Zooms reais na gravação de tela:** só onde a fala cita um clique/menu/campo real. **Obrigatório:** extraia quadros reais de `base_cut.mp4` com grade 10×10 (`ffmpeg -vf scale=640:360,drawgrid=w=64:h=36:t=1:c=yellow@0.35`) nos instantes escolhidos e **meça `(originX, originY)`** garantindo que **gatilho + resultado** caibam no quadro e a bolinha nunca cubra o alvo!
   - **Tipografia cinética limpa:** no máximo 2–4 frases-chave onde a tela não mostra a ideia (sem caixinha, sem eyebrow).
2. *(Opcional)* Mostre o plano numerado no chat para o usuário aprovar antes de montar.

---

### Etapa 4 — Montagem no HyperFrames (v2)
Leia `/hyperframes`, `/hyperframes-core`, `/hyperframes-keyframes` e `/hyperframes-audio` conforme necessário:
1. Copie `templates/youtube-16x9/` (ou `templates/shorts-9x16/`) para `projects/<nome>/hf-16x9/`.
2. Vincule `base_cut.mp4` (e `cam_cut.mp4`, se existir) em `assets/`.
3. Ajuste `data-duration` no `#root` e nos `<video>`.
4. Configure os helpers já prontos no template (`screenZoom`, `camToBubble`, `camToReading`, `camToFullscreen`, `animateChapter`).
5. **Legendas na tela (se solicitado `burned-in`):**
   ```bash
   <PY> scripts/inject_captions.py \
     --captions "projects/<nome>/work/captions_groups.json" \
     --html "projects/<nome>/hf-16x9/index.html"
   ```
6. **Música / SFX (opcional):** todo `<audio>` precisa de `id` único; use `/hyperframes-audio` para *Voiceover Carve / Ducking*.

---

### Etapa 5 — Validação, Conferência Visual de Quadros e Render Final
1. Valide o contrato do HyperFrames:
   ```bash
   npx --yes hyperframes check projects/<nome>/hf-16x9 --json
   ```
2. **Conferência visual obrigatória (Piso #9):** gere 6–8 snapshots nos momentos-chave (abertura, bolha, capítulo, zoom, respiro, fechamento) e **olhe o `contact-sheet.jpg`** antes de renderizar:
   ```bash
   npx --yes hyperframes snapshot projects/<nome>/hf-16x9 --at <t1,t2,t3,t4,t5,t6> -o projects/<nome>/work/snaps
   ```
3. Para motions isolados, verifique ritmo com:
   ```bash
   <PY> scripts/check_parado.py projects/<nome>/render/<motion>.mp4
   ```
4. Abra o preview (`npx --yes hyperframes preview projects/<nome>/hf-16x9`) ou renderize o MP4 final:
   ```bash
   npx --yes hyperframes render projects/<nome>/hf-16x9 -o projects/<nome>/render/final.mp4
   ```

---

## Skills Complementares Recomendadas
- **`claude-video` (`/watch`):** inspecionar vídeos brutos/referências e revisar o render final.
- **`cinematic-skills` (`shot-director` / `still-to-film`):** direção de câmera e parallax 3D em imagens estáticas.
- **`rea-video`:** engenharia reversa de vídeos de referência (`VIDEO.md`).
- **`threejs-skills`:** elementos e cenas 3D em WebGL/WebGPU dentro do HyperFrames.
- **`matt-j-penny/storyboard`:** storyboard de quadros estáticos revisáveis antes de animar motions complexos.
- **`matt-j-penny/rough-cut`:** técnicas adicionais de decupagem para talking-head.
