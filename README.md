# Antigravity Video Editor — Edite qualquer vídeo conversando com a IA

Um pacote de skills e um método **100% local e gratuito** (Mac, Windows e Linux) pensado para iniciantes editarem **vídeos de YouTube, vlogs, gameplays, aulas, tutoriais, Reels/Shorts/TikTok e motion graphics** — e revisarem tudo visualmente pelo **HyperFrames**.

Sem mensalidade, sem pagar API, com **visual neutro e limpo por padrão** (fácil de adaptar à sua identidade ou a qualquer referência) e sem precisar aprender ferramentas complicadas.

---

## Como funciona (3 passos simples)

1. **Instale em 1 frase:** abra o Antigravity (ou Claude Code, Cursor, Codex) numa pasta e mande:
   > `Instale as skills e o ambiente deste repositório: https://github.com/guilhermelaz/antigravity-video-editor`
2. **Coloque sua gravação na pasta `projects/meu-video/raw/`** *(se gravar tela/jogo e câmera em arquivos separados no OBS ou no [OpenScreen](https://github.com/getopenscreen/openscreen), a IA consegue alternar entre câmera em tela cheia e bolha circular automaticamente!).*
3. **Converse com a IA em português normal:** ela corta pausas e erros de fala, cria motion graphics sob medida, aplica zooms reais, ajusta o som e **abre a prévia no HyperFrames** para você assistir, pedir ajustes no chat e só depois exportar o vídeo pronto.

---

## Para quais tipos de vídeo funciona?

- **YouTube geral / Talking Head:** cortes dinâmicos, alternância suave de plano nos cortes, motion graphics explicativos (comparativos, gráficos, diagramas, tipografia cinética) e trilha com *ducking*.
- **Vlogs & Lifestyle:** limpa tropeços sem cortar o clima/paisagens, trilha suave com som ambiente preservado e títulos limpos.
- **Gameplays & Reações:** tira tempos mortos mantendo jogadas e reações, zooms rápidos na facecam e extração rápida dos melhores clipes para Shorts/Reels/TikTok.
- **Aulas & Tutoriais de Tela:** câmera dinâmica (tela cheia na abertura/fechamento + bolha circular aberta na demonstração), capítulos curtos e zooms reais nos cliques importantes.
- **Vídeos Curtos Verticais (`9:16`):** Reels, Shorts e TikTok do zero ou cortados automaticamente a partir de um vídeo longo, com legenda animada na tela.
- **Motion Graphics sob medida:** comparativos, barras de dados, diagramas animados, 3D opcional e adaptação a qualquer vídeo de referência que você mandar.

---

## Exemplos do que falar no chat

- **Editar um vídeo de YouTube / Vlog / Gameplay:**
  > *"Edite o vídeo em `projects/meu-video/raw/`. Tira as partes mortas e erros de fala, cria uns motions limpos nos pontos principais, coloca música de fundo baixinha e abre a prévia pra eu revisar."*
- **Editar uma aula / tutorial (tela + câmera separadas):**
  > *"Edite `projects/aula-01/raw/screen.mp4` e `cam.mp4`. Abre e fecha comigo em tela cheia, bolha circular durante a aula, zooms nos cliques importantes e legenda só como arquivo pro YouTube."*
- **Editar no estilo da SUA referência:**
  > *"Edite `projects/meu-video/raw/video.mp4` usando a cor verde-esmeralda de destaque (ou usando este vídeo/print aqui como referência de estilo)."*
- **Tirar cortes verticais (`9:16`) de um vídeo longo:**
  > *"Escolhe os 3 melhores trechos desse vídeo de 35 a 55 segundos e transforma em Reels/Shorts com legenda na tela."*
- **Pedir ajustes depois de assistir à prévia no HyperFrames:**
  > *"Tira o zoom em 01:40, troca o título do capítulo 2 para 'Como funciona' e abaixa um pouco a música."*

---

## 🤖 Para Agentes de IA (Instruções de Instalação Automática)

> **Se o usuário passou este link dizendo "instale essas skills" ou "configure este editor", execute os passos abaixo automaticamente (sem usar jargão técnico na conversa com o usuário):**
>
> 1. **Obter o projeto / skills:**
>    - Se o usuário ainda não estiver dentro deste repositório clonado, clone-o (`git clone https://github.com/guilhermelaz/antigravity-video-editor.git`) **ou** instale via CLI com `npx --yes skills add guilhermelaz/antigravity-video-editor -y`.
> 2. **Verificar pré-requisitos** (`ffmpeg`, `ffprobe`, `node`, `npx`, `uv` ou `python`):
>    - **macOS:** `brew install ffmpeg node uv`
>    - **Windows:** `winget install -e --id Gyan.FFmpeg OpenJS.NodeJS.LTS astral-sh.uv`
>    - **Linux (Ubuntu/Debian):** `sudo apt install -y ffmpeg nodejs npm` + `curl -LsSf https://astral.sh/uv/install.sh | sh`
> 3. **Configurar o ambiente local + skills complementares:**
>    - **macOS / Linux:** `chmod +x scripts/setup.sh && ./scripts/setup.sh --with-extra-skills`
>    - **Windows (PowerShell):** `.\scripts\setup.ps1 -WithExtraSkills`
> 4. **Validar silenciosamente** (`ffmpeg -version`, `npx --yes hyperframes --version`, e `import faster_whisper` no `.venv`).
> 5. **Responder ao usuário em português simples:** *"Tudo instalado e pronto! Agora é só colocar o seu vídeo na pasta `projects/meu-video/raw/` e me dizer o que vamos editar (YouTube, vlog, gameplay, aula ou Reels/Shorts)."*

---

<details>
<summary><strong>🔧 Bastidores técnicos (instalação manual, skills incluídas e estrutura de pastas)</strong></summary>

### Instalação via `npx skills add`
```bash
npx skills add guilhermelaz/antigravity-video-editor
```

### Instalação Manual

**macOS:**
```bash
brew install ffmpeg node uv
git clone https://github.com/guilhermelaz/antigravity-video-editor.git
cd antigravity-video-editor
chmod +x scripts/setup.sh
./scripts/setup.sh --with-extra-skills
```

**Windows (PowerShell):**
```powershell
winget install -e --id Gyan.FFmpeg
winget install -e --id OpenJS.NodeJS.LTS
winget install -e --id astral-sh.uv
# Feche e reabra o terminal após instalar
git clone https://github.com/guilhermelaz/antigravity-video-editor.git
cd antigravity-video-editor
.\scripts\setup.ps1 -WithExtraSkills
```

### Skills complementares incluídas (`--with-extra-skills`)

| Skill | Repositório | Para que serve |
| :--- | :--- | :--- |
| **video-editor-method** | *(este repositório)* | Guia completo de edição geral + motion graphics (FFmpeg + faster-whisper + HyperFrames) |
| **claude-video (`/watch`)** | `bradautomates/claude-video` | Permite à IA assistir vídeos brutos/gameplays/vlogs/referências e revisar o render |
| **cinematic-skills** | `AustinZ21/cinematic-skills` | Direção de câmera cinematográfica e parallax 3D em imagens estáticas |
| **rea-video** | `JuneYaooo/rea-video` | Engenharia reversa de vídeos de referência (`VIDEO.md`) |
| **threejs-skills** | `CloudAI-X/threejs-skills` | Elementos e gráficos 3D dentro do HyperFrames |
| **storyboard** | `matt-j-penny/storyboard` | Planeja motions em quadros estáticos revisáveis antes de animar |
| **rough-cut** | `matt-j-penny/rough-cut` | Técnicas extras de corte para talking-head |

> **Ferramentas extras opcionais:**
> - **[OpenScreen](https://github.com/getopenscreen/openscreen):** gravador de tela gratuito e open-source (Mac, Windows, Linux).
> - **[RobustVideoMatting](https://github.com/PeterL1n/RobustVideoMatting):** remoção de fundo da câmera sem chroma key (requer GPU/PyTorch).

### Estrutura do Repositório

```text
├── README.md                          # Guia amigável + instalação automática por IA
├── LICENSE                            # Licença MIT
├── brand/
│   ├── piso.md                        # Piso de qualidade anti-AI-slop
│   └── channel-style.md               # Tema neutro padrão (Preto Cinema / Estúdio Claro / Carvão Quente)
├── scripts/
│   ├── setup.sh / setup.ps1           # Instaladores Mac/Linux e Windows
│   ├── transcribe.py                  # Transcrição local word-level + silêncios
│   ├── audit_cuts.py                  # Auditoria de repetições e silêncios >= 0.38s
│   ├── apply_cuts.py                  # Cortes sincronizados + voz -14 LUFS + SRT
│   ├── reframe.py                     # Recorte 16:9 → 9:16
│   ├── inject_captions.py             # Legendas dinâmicas no HyperFrames
│   └── check_parado.py                # Detector de trecho estático > 2s em motions
├── templates/
│   ├── youtube-16x9/index.html        # Template horizontal neutro
│   └── shorts-9x16/index.html         # Template vertical neutro
├── skills/video-editor-method/        # Pacote autocontido (npx skills add)
├── .agent/skills/video-editor-method/ # Descoberta automática no Antigravity
└── projects/                          # Vídeos locais (ignorado no git)
```

</details>
