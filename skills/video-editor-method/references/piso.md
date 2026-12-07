# Piso de Qualidade (Anti-AI-Slop)

Regras técnicas e editoriais fixas que toda edição deve respeitar — independente da identidade visual do canal do aluno.

1. **Zero erro no HyperFrames:** `npm exec --offline -- hyperframes check --json` deve passar sem erros antes de renderizar.
2. **Legibilidade garantida:** texto mínimo de `26px` em 1080p; conteúdo principal dentro de `90%` (action-safe) e textos/legendas dentro de `80%` (title-safe) — nunca competir com a barra de progresso do player do YouTube.
3. **100% determinístico:** sem `Math.random()`, `Date.now()` ou `repeat: -1` solto; qualquer micro-tremor usa semente fixa.
4. **Sem "legenda de IA" (Anti-Slop):**
   - Nada de caixinhas genéricas com *eyebrow/kicker* ("PASSO 1 · ORGANIZAÇÃO"), subtítulo explicativo repetindo o que você já falou, selo redundante ou pilha de chips.
   - Ação que a gravação de tela já mostra (clicar em botão, abrir menu, digitar) vira **zoom real na tela**, nunca lower-third nem texto por cima.
   - Texto na tela só existe para o que a gravação **não** mostra (uma frase-chave, um número com fonte, ou um cartão de capítulo curto de `2.0–2.5s` em corte seco).
5. **Enquadramento real de zoom:** todo zoom na gravação de tela mostra a **cadeia inteira da ação** (gatilho + resultado juntos), com coordenadas conferidas em quadro real com grade — e nunca deixa a bolinha da câmera cobrir o assunto do zoom nem exibe borda vazia fora do 16:9.
6. **Enquadramento natural da câmera (bolha circular):** usar recorte aberto (`circle(520px at 50% 50%)` em 1080p = ~96% da altura da webcam) mostrando cabeça + ombros com respiro natural — nunca dar zoom apertado só no rosto.
7. **Produto real intacto:** quando o vídeo mostra um software/site real, mostrar a interface real dele (sem redesenhar em card fictício).
8. **Ritmo vivo (Regra dos 2 segundos em motions):** nenhuma animação/motion fica congelada na tela por mais de `2.0s` (validar com `scripts/check_parado.py <mp4>`).
9. **Conferência visual obrigatória:** antes do render final do MP4, gerar snapshots (`npm exec --offline -- hyperframes snapshot --at ...`) nos momentos-chave e inspecionar visualmente o `contact-sheet.jpg`.
10. **Decupagem auditada (sem erros de fala nem pausas mortas):** antes de rodar `apply_cuts.py`, passar `cuts.json` pelo `scripts/audit_cuts.py` — revisar cada repetição/gaguejo apontado e aparar qualquer silêncio residual ≥ `0.38s` (`--auto-trim-silences --max-silence 0.38 --pad 0.09`). Silêncio com ação na tela (esperar carregar ou digitar calado) também sai, salvo pedido explícito do usuário.
