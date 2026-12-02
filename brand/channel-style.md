# Identidade Visual & Regras de Edição do Canal

> Edite este arquivo para adaptar o método ao visual do seu canal ou curso.
> O agente sempre lê este arquivo antes de montar os cortes, zooms, overlays, legendas e mixagem.

## 1. Paleta de Cores
- **Primária (Destaque / Palavra ativa):** `#FACC15` (Amarelo vibrante)
- **Secundária (Badge / Barra lateral):** `#38BDF8` (Azul ciano)
- **Fundo de Cards / Overlays:** `rgba(15, 23, 42, 0.88)` (Slate escuro translúcido)
- **Texto Principal:** `#F8FAFC` (Branco suave)
- **Borda / Sutil:** `rgba(255, 255, 255, 0.14)`

## 2. Tipografia
- **Títulos e Legendas Curtas:** `Inter`, `system-ui`, `sans-serif` (Peso 800, caixa alta opcional em Shorts)
- **Corpo / Lower Thirds / Tópicos:** `Inter`, `system-ui`, `sans-serif` (Peso 500–600)

## 3. Ritmo de Cortes (Decupagem)
- **Aulas / Vídeos Longos (16:9):**
  - Remover silêncios acima de `0.55s` mantendo margem de respiro (`pad: 0.12s`) para a fala soar natural.
  - Remover erros de fala, travadas, "ééé / humm" longos e takes repetidos (manter sempre o último take completo e claro).
- **Vídeos Curtos (9:16 — Shorts / Reels / TikTok):**
  - Ritmo mais ágil: silêncios acima de `0.30s` removidos (`pad: 0.08s`).
  - Gancho forte nos primeiros 2 segundos.

## 4. Zooms e Motions na Tela (Ocasionais e Customizáveis)
- **Frequência em Vídeos Longos (16:9):**
  - 1 punch-in sutil a cada `20–35s` (ou em momentos de ênfase / mudança de tópico).
  - Escala recomendada: `1.00 → 1.12` (suave, ease `power2.inOut`, duração `0.35s` para entrar e `0.35s` para voltar — ou corte seco em `1.12` durante uma frase de impacto).
  - Lower-third (nome do módulo / tópico da aula) no início e em cada virada de capítulo.
  - Cards laterais / bullet points quando listar 2+ passos ou conceitos importantes.
- **Frequência em Vídeos Curtos (9:16):**
  - Zoom dinâmico leve (`1.00 → 1.08` ou `1.12`) a cada `6–10s` ou na palavra-chave principal.
  - Evitar poluição visual: manter foco no rosto + legenda limpa.

## 5. Legendas (Opcionais)
- **Vídeo Longo (16:9):**
  - Padrão: **desligadas na tela** (`srt` gerado automaticamente para subir como CC no YouTube).
  - Se ativadas na tela (`burned-in`): estilo limpo e discreto na base, dentro da área segura (80% title-safe).
- **Vídeo Curto (9:16):**
  - Padrão: **ativadas na tela** (`burned-in`), 2–4 palavras por bloco, destaque na palavra ativa, posicionadas no terço inferior seguro (acima dos botões do Reels/Shorts).

## 6. Áudio, Música de Fundo (BGM) e SFX
- **Voz:** normalizada em `-14 LUFS` (padrão YouTube), filtro `highpass=80Hz`.
- **BGM (Trilha de Fundo):**
  - Volume base discreto (`0.08` a `0.14` durante a fala; até `0.25` em pausas/abertura).
  - Sempre aplicar **Voiceover Carve / Ducking** (`hyperframes-audio`) para a música nunca competir com a voz.
- **SFX (Efeitos Sonoros):**
  - `whoosh` sutil (`volume: 0.18`) na entrada de cards/títulos.
  - `pop` sutil (`volume: 0.15`) em destaques curtos ou listas.
  - Nunca exagerar em SFX durante aulas técnicas.
