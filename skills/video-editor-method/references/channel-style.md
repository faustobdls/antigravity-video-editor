# Identidade Visual & Regras de Edição (Tema Neutro Padrão)

> Este arquivo define o **padrão neutro** da skill (sem identidade presa a nenhum canal).
> Personalize as cores, o ritmo e o estilo aqui — ou mande um vídeo/print de referência no chat para a IA adaptar tudo ao **seu** estilo.

## 1. Atmosfera Visual Neutra (Padrão: Preto Cinema)
- **Preto Cinema (Padrão):** fundo `#09090b` → `#18181b`, superfícies `#141417`, texto `#fafafa`, destaque neutro `#ffffff` / `#d4d4d8`, borda `rgba(255,255,255,0.16)`.
- **Estúdio Claro (Alternativa neutra):** fundo `#f8fafc` → `#e2e8f0`, superfícies `#ffffff`, texto `#0f172a`, destaque `#18181b`, borda `rgba(15,23,42,0.14)`.
- **Carvão Quente (Alternativa neutra):** fundo `#0c0a09` → `#1c1917`, superfícies `#171412`, texto `#fafaf9`, destaque `#e7e5e4`, borda `rgba(255,255,255,0.14)`.
- **Cor da sua marca (opcional):** troque apenas `--brand-accent` nos templates ou diga no chat (ex: *"usa verde-esmeralda como cor de destaque"*).

## 2. Tipografia
- **Títulos, Capítulos e Frases Cinéticas:** `Inter`, `system-ui`, `sans-serif` (Peso `800`, tracking `-0.03em`)
- **Números / Metadados / Tempo:** `ui-monospace`, `monospace` (Peso `700`, tracking `0.18em`)

## 3. Ritmo de Cortes por Tipo de Vídeo
- **YouTube Geral / Talking Head / Aulas (`16:9`):**
  - Remover silêncios reais acima de `0.38s` mantendo respiro natural (`~0.15s` entre falas).
  - Remover *false starts*, gaguejos, frases repetidas e regravações (ficar com o último take limpo).
  - Alternar plano no talking head (`100% ↔ 107%`) nos cortes para disfarçar *jump cuts*.
- **Vlogs & Lifestyle (`16:9` ou `9:16`):**
  - Preservar momentos visuais e som ambiente quando a cena mostra ação/paisagem (não picotar respiros que dão clima ao vídeo).
  - Cortar apenas trechos mortos reais, tropeços de fala e partes repetitivas.
- **Gameplays & Reações (`16:9` e cortes `9:16`):**
  - Manter momentos de ação intensa, jogadas e reações mesmo quando não há fala contínua; cortar apenas esperas longas, telas de loading e trechos sem ação.
  - Zooms de reação rápidos (`1.00 → 1.15`) na facecam em sustos, risadas ou jogadas épicas.
- **Vídeos Curtos Verticais (`9:16` — Reels / Shorts / TikTok):**
  - Gancho nos primeiros 2 segundos; silêncios acima de `0.30s` removidos (`pad: 0.08s`).

## 4. Câmera, Zooms e Motion Graphics
- **Curvas oficiais:** entradas em `expo.out` (`0.50–0.65s`), saídas em `power3.inOut` / `power4.in`.
- **Câmera separada (`cam.mp4`):**
  - Abertura, opiniões e fechamento em **tela cheia** (olho no olho).
  - Durante tela/gameplay: **Bolha Circular Aberta** (`circle(520px at 50% 50%)`, `scale: 0.30` — mostra cabeça + ombros, sem zoom exagerado no rosto, aro neutro translúcido).
  - Em falas longas sem ação na tela: **Layout de Respiro** (tela em moldura limpa à esquerda + bolha maior à direita).
- **Motion Graphics sob medida:**
  - Sempre nascem do conteúdo falado (comparativos com foco/profundidade, barras de dados, diagramas animados, tipografia cinética limpa, 3D opcional) usando a atmosfera neutra acima ou a referência visual que o criador enviar.

## 5. Legendas (Opcionais)
- **Vídeos Longos (`16:9`):** padrão `apenas arquivo .srt` para subir no YouTube (CC); legenda na tela só quando pedido.
- **Vídeos Curtos (`9:16`):** padrão `legendas dinâmicas na tela` dentro da zona segura.

## 6. Áudio, Trilha (BGM) e SFX
- **Voz:** nivelada no padrão do YouTube (`-14 LUFS`), limpeza leve de graves (`highpass=80Hz`).
- **Música de fundo:**
  - Aulas técnicas: padrão sem música (voz limpa), salvo se o criador pedir.
  - YouTube geral, vlogs, gameplays e Shorts: trilha com *ducking* automático (`hyperframes-audio`) para nunca brigar com a voz.
- **SFX:** sutis e pontuais (`whoosh`, `pop`, `click`) nos motions e transições importantes — sem exagero.
