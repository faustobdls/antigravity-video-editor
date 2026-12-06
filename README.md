# Antigravity Video Editor — Edite seus vídeos conversando com a IA

Um pacote de skills e um método **100% local e gratuito** (Mac, Windows e Linux) para qualquer pessoa — mesmo sem saber editar — transformar gravações brutas em **aulas, vídeos de YouTube (`16:9`) e Reels/Shorts (`9:16`)** e **revisar tudo visualmente no HyperFrames**.

Sem mensalidade, sem pagar API e sem precisar aprender ferramentas complicadas.

---

## Como funciona (3 passos simples)

1. **Instale em 1 frase:** abra o Antigravity (ou Claude Code, Cursor, Codex) numa pasta e mande:
   > `Instale as skills e o ambiente deste repositório: https://github.com/guilhermelaz/antigravity-video-editor`
2. **Jogue sua gravação na pasta `projects/meu-video/raw/`** *(dica: se gravar tela e câmera separadas no OBS ou no [OpenScreen](https://github.com/getopenscreen/openscreen), sua câmera vira uma bolinha circular dinâmica que abre em tela cheia na intro e no final!).*
3. **Converse com a IA em português normal:** ela corta pausas e erros de fala, aplica zooms reais nos seus cliques, cria capítulos limpos e **abre a prévia no HyperFrames** para você assistir, pedir ajustes no chat e só depois exportar o MP4 pronto.

---

## Exemplos do que falar no chat

Depois de colocar o vídeo na pasta, basta conversar normalmente:

- **Editar uma aula ou vídeo de YouTube:**
  > *"Quero editar o vídeo que coloquei em `projects/aula-01/raw/`. Tira as pausas e erros de fala, coloca zooms nos cliques importantes, capítulos curtos e deixa a legenda só como arquivo pro YouTube."*
- **Editar um vídeo curto vertical (Reels / Shorts / TikTok):**
  > *"Edite `projects/short-01/raw/video.mp4` no formato vertical, ritmo rápido e legenda animada na tela."*
- **Tirar cortes verticais de uma aula longa:**
  > *"Escolhe os 3 melhores trechos dessa aula de 40 segundos e transforma em Reels/Shorts com legenda na tela."*
- **Pedir ajustes depois de assistir à prévia no HyperFrames:**
  > *"Tira o zoom em 01:40, troca o título do capítulo 2 para 'Criando o quadro' e abaixa um pouco a música."*

---

## O que o método faz por você

- **Corta silêncios, pausas e erros de fala** (frases repetidas, gaguejos e regravações) mantendo tela e câmera sincronizadas.
- **Visual limpo de vídeo real (sem cara de "template de IA"):** câmera dinâmica em bolha circular aberta (mostrando cabeça + ombros), abertura e fechamento em tela cheia, capítulos curtos em corte seco e zooms reais nos botões/menus que você explica.
- **Revisão visual no [HyperFrames](https://github.com/heygen-com/hyperframes):** você assiste na timeline antes de exportar o vídeo final e pode pedir ajustes no chat quantas vezes quiser.
- **Legendas opcionais e áudio limpo:** voz nivelada no padrão do YouTube, música de fundo que abaixa sozinha quando você fala e legenda na tela ou arquivo pronto pro YouTube.

> **Dica de gravador gratuito (Mac, Windows e Linux):** recomendamos o **[OpenScreen](https://github.com/getopenscreen/openscreen)** ou o **OBS Studio** gravando tela e câmera em arquivos separados.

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
> 5. **Responder ao usuário em português simples:** *"Tudo instalado e pronto! Agora é só colocar o seu vídeo bruto na pasta `projects/meu-video/raw/` e me avisar aqui no chat qual vídeo vamos editar."*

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
| **video-editor-method** | *(este repositório)* | Guia completo de edição local (FFmpeg + faster-whisper + HyperFrames) |
| **claude-video (`/watch`)** | `bradautomates/claude-video` | Permite à IA assistir vídeos brutos/referências e revisar o render |
| **cinematic-skills** | `AustinZ21/cinematic-skills` | Direção de câmera e parallax 3D em imagens estáticas |
| **rea-video** | `JuneYaooo/rea-video` | Engenharia reversa de vídeos de referência (`VIDEO.md`) |
| **threejs-skills** | `CloudAI-X/threejs-skills` | Elementos e gráficos 3D dentro do HyperFrames |
| **storyboard** | `matt-j-penny/storyboard` | Planeja motions em quadros estáticos revisáveis antes de animar |
| **rough-cut** | `matt-j-penny/rough-cut` | Técnicas extras de corte para talking-head |

> **Extra avançado opcional:** [RobustVideoMatting](https://github.com/PeterL1n/RobustVideoMatting) para remover fundo da câmera sem chroma key (requer GPU/PyTorch).

### Estrutura do Repositório

```text
├── README.md                          # Guia amigável + instalação automática por IA
├── LICENSE                            # Licença MIT
├── brand/
│   ├── piso.md                        # Piso de qualidade anti-AI-slop
│   └── channel-style.md               # Atmosferas neutras, ritmo, câmera e áudio
├── scripts/
│   ├── setup.sh / setup.ps1           # Instaladores Mac/Linux e Windows
│   ├── transcribe.py                  # Transcrição local word-level + silêncios
│   ├── audit_cuts.py                  # Auditoria de repetições e silêncios >= 0.38s
│   ├── apply_cuts.py                  # Cortes sincronizados + voz -14 LUFS + SRT
│   ├── reframe.py                     # Recorte 16:9 → 9:16
│   ├── inject_captions.py             # Legendas dinâmicas no HyperFrames
│   └── check_parado.py                # Detector de trecho estático > 2s em motions
├── templates/
│   ├── youtube-16x9/index.html        # Template horizontal v2
│   └── shorts-9x16/index.html         # Template vertical
├── skills/video-editor-method/        # Pacote autocontido (npx skills add)
├── .agent/skills/video-editor-method/ # Descoberta automática no Antigravity
└── projects/                          # Vídeos locais (ignorado no git)
```

</details>
