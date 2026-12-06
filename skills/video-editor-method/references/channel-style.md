# Identidade Visual & Regras de Edição (v2 — Linguagem Real de Vídeo)

> Edite este arquivo para personalizar o método para o seu canal ou curso.
> O agente lê este arquivo junto com `brand/piso.md` antes de planejar cortes, câmera, capítulos e mixagem.

## 1. Atmosfera Visual (Escolha 1 padrão neutro ou personalize)
- **Atmosfera padrão:** `Preto Cinema` (`#09090b` → `#18181b`, texto `#fafafa`, detalhe `rgba(255,255,255,0.32)`)
- **Outras opções prontas:**
  - `Estúdio Claro` (`#f8fafc` → `#e2e8f0`, texto `#0f172a`, detalhe `rgba(15,23,42,0.25)`)
  - `Carvão Quente` (`#0c0a09` → `#1c1917`, texto `#fafaf9`, detalhe `rgba(255,255,255,0.28)`)
- **Cor de destaque (opcional para legendas em Shorts):** `#FACC15` (ou a cor da sua marca)

## 2. Tipografia
- **Títulos de Capítulo e Frases Cinéticas:** `Inter`, `system-ui`, `sans-serif` (Peso `800`, tracking `-0.03em`)
- **Números / Metadados:** `ui-monospace`, `monospace` (Peso `700`, tracking `0.2em`)

## 3. Ritmo de Cortes (Decupagem)
- **Aulas / Vídeos Longos (16:9):**
  - Remover silêncios reais acima de `0.38s` mantendo ar natural de `~0.15s` entre falas (`--max-silence 0.38 --pad 0.09` via `scripts/audit_cuts.py`).
  - Remover *false starts*, gaguejos, frases repetidas/abortadas e regravações (manter sempre o último take limpo) — auditado frase a frase + `scripts/audit_cuts.py`.
  - Silêncio enquanto clica/digita/espera carregar também sai (o corte segue a fala).
  - Quando houver tela e câmera separadas (`screen.mp4` + `cam.mp4`), aplicar o **mesmo `cuts.json`** nos dois arquivos para sincronia exata.
- **Vídeos Curtos (9:16 — Shorts / Reels / TikTok):**
  - Ritmo mais ágil: silêncios acima de `0.30s` removidos (`pad: 0.08s`).

## 4. Câmera Dinâmica e Zooms (Inspirados em Vídeo Real)
- **Curvas oficiais:** entradas em `expo.out` (`0.55–0.65s`), saídas em `power3.inOut` / `power4.in` — nunca *bounce* genérico.
- **Câmera separada (`cam.mp4`):**
  - **Abertura e fechamento:** câmera em **tela cheia** (olho no olho), com punch-in leve (`1.00 → 1.07`) nos cortes/ênfases.
  - **Durante a demonstração de tela:** transição suave para **Bolha Circular Flutuante** no canto inferior direito (`circle(520px at 50% 50%)`, `scale: 0.30`, mostrando cabeça + ombros sem zoom excessivo no rosto, acima da barra do player).
  - **Layout de Respiro (fala longa > 15s sem clique na tela):** tela recua para moldura limpa à esquerda (`scale: 0.63`) e bolinha cresce à direita (`scale: 0.44`) com espaço livre entre os dois.
- **Zooms na gravação de tela:**
  - Apenas quando ajuda a ler um clique, menu ou campo citado na fala.
  - Escala `1.40x–1.75x`, sempre enquadrando **gatilho + resultado** medidos em quadro real com grade.

## 5. Capítulos e Texto na Tela
- **Viradas reais de tópico:** **Cartão de Capítulo Curto (`2.1s`, corte seco)** em tela cheia limpa (`01` + linha fina + título curto de 2–4 palavras). Nunca usar caixinha de lower-third disputando espaço com o player.
- **Tipografia Cinética Limpa:** apenas 2–4 momentos no vídeo para frases-chave que a tela não mostra — texto branco centralizado palavra-por-palavra sobre *scrim* radial sutil, sem caixa.

## 6. Legendas (Opcionais)
- **Vídeo Longo (16:9):** padrão `apenas .srt` (gerado sincronizado pós-corte para subir como CC no YouTube).
- **Vídeo Curto (9:16):** padrão `burned-in` (2–4 palavras por bloco, área segura acima dos ícones).

## 7. Áudio, Música de Fundo (BGM) e SFX
- **Voz:** normalizada em `-14 LUFS` (padrão YouTube), `highpass=80Hz`.
- **Aulas técnicas de curso:** padrão sem música (voz limpa); para YouTube, trilha discreta (`0.08–0.12`) com **Voiceover Carve / Ducking** automático (`hyperframes-audio`).
