# Antigravity Video Editor (v2) — Método 100% Local e Grátis

Um fluxo completo de edição de vídeos conduzido por IA (**100% local, sem APIs pagas, sem mensalidade e compatível com Mac, Windows e Linux**), pensado para aulas, vídeos longos de YouTube (`16:9`) e cortes verticais (`9:16`) com **linguagem real de vídeo (zero AI slop)**.

Combina ferramentas gratuitas e open-source:
- **FFmpeg:** cortes limpos sincronizados (tela + câmera), normalização de voz (`-14 LUFS`) e recorte `9:16`.
- **faster-whisper (local):** transcrição palavra-por-palavra em PT-BR para remover erros de fala, *false starts* e gerar legendas sincronizadas.
- **[HyperFrames](https://github.com/heygen-com/hyperframes):** câmera dinâmica (tela cheia ↔ bolha circular aberta ↔ layout de respiro), zooms reais medidos quadro a quadro, capítulos curtos em corte seco, tipografia cinética limpa, mixagem com *ducking* automático e **preview visual em timeline**.
- **[OpenScreen](https://github.com/getopenscreen/openscreen) (Recomendado para gravar):** gravador de tela gratuito e open-source (Mac, Windows, Linux) sem marca d'água — ou OBS gravando tela e câmera em faixas separadas.

---

## Instalação em 1 frase (passe este repositório para a sua IA)

Abra o **Antigravity** (ou Claude Code, Cursor, Codex) na pasta onde quer editar seus vídeos e mande esta mensagem:

> **Prompt para copiar e colar:**
> `Clone/instale as skills e o ambiente deste repositório: https://github.com/guilhermelaz/antigravity-video-editor. Siga as instruções da seção "Para Agentes de IA" no README.md.`

Ou instale a skill diretamente via CLI em qualquer agente compatível com Agent Skills:

```bash
npx skills add guilhermelaz/antigravity-video-editor
```

---

## 🤖 Para Agentes de IA (Instruções de Instalação Automática)

> **Se o usuário passou este link dizendo "instale essas skills" ou "configure este editor", execute os passos abaixo automaticamente:**
>
> 1. **Obter o projeto / skills:**
>    - Se o usuário ainda não estiver dentro deste repositório clonado, clone-o para uma pasta local (`git clone https://github.com/guilhermelaz/antigravity-video-editor.git`) **ou** instale a skill com `npx --yes skills add guilhermelaz/antigravity-video-editor -y`.
> 2. **Verificar pré-requisitos do sistema** (`ffmpeg`, `ffprobe`, `node`, `npx`, `uv` ou `python`):
>    - **macOS:** se faltar algum, informe/instale com `brew install ffmpeg node uv`.
>    - **Windows:** se faltar algum, informe/instale com `winget install -e --id Gyan.FFmpeg OpenJS.NodeJS.LTS astral-sh.uv`.
>    - **Linux (Ubuntu/Debian):** `sudo apt install -y ffmpeg nodejs npm` + `curl -LsSf https://astral.sh/uv/install.sh | sh`.
> 3. **Configurar o ambiente local (100% offline/grátis) + skills complementares:**
>    - **macOS / Linux:** `chmod +x scripts/setup.sh && ./scripts/setup.sh --with-extra-skills`
>    - **Windows (PowerShell):** `.\scripts\setup.ps1 -WithExtraSkills`
> 4. **Validar instalação:** confirme que `ffmpeg -version`, `npx --yes hyperframes --version` e `.venv/bin/python -c "import faster_whisper"` (ou `.venv\Scripts\python.exe -c "import faster_whisper"` no Windows) retornam sucesso.
> 5. **Finalizar:** avise o usuário em português que tudo está pronto e pergunte qual vídeo bruto ele deseja colocar em `projects/<nome>/raw/` para começar a editar.

---

## O que mudou na v2 (Linguagem Real de Vídeo)

- [x] **Piso Anti-AI-Slop ([brand/piso.md](brand/piso.md)):** elimina caixinhas genéricas com eyebrow/selo redundante e proíbe lower-thirds disputando espaço com a barra do player do YouTube.
- [x] **Câmera dinâmica com tela + câmera separadas:** abertura e fechamento em **tela cheia**, transição suave para **bolha circular aberta** (mostrando cabeça + ombros, sem zoom excessivo no rosto) e **layout de respiro** (tela em moldura à esquerda + bolinha maior à direita nas falas longas).
- [x] **Zooms reais medidos em grade 10×10:** ações na tela (clicar em botões, abrir menus) viram zooms suaves (`expo.out`) enquadrando gatilho + resultado, conferidos visualmente em `contact-sheet.jpg` antes do render final.
- [x] **Capítulos curtos (`2.1s`, corte seco) e Tipografia Cinética Limpa** (3 atmosferas neutras prontas em [brand/channel-style.md](brand/channel-style.md): `Preto Cinema`, `Estúdio Claro`, `Carvão Quente`).
- [x] **Detector de tela parada (`scripts/check_parado.py`):** garante ritmo vivo em motions (nada estático por mais de `2s`).

---

## Instalação Manual (Mac e Windows)

### macOS
```bash
brew install ffmpeg node uv
git clone https://github.com/guilhermelaz/antigravity-video-editor.git
cd antigravity-video-editor
chmod +x scripts/setup.sh
./scripts/setup.sh --with-extra-skills
```

### Windows (PowerShell)
```powershell
winget install -e --id Gyan.FFmpeg
winget install -e --id OpenJS.NodeJS.LTS
winget install -e --id astral-sh.uv
# Feche e reabra o terminal após instalar
git clone https://github.com/guilhermelaz/antigravity-video-editor.git
cd antigravity-video-editor
.\scripts\setup.ps1 -WithExtraSkills
```

---

## Prompts prontos para usar no chat

Coloque seus brutos em `projects/aula-01/raw/` (`screen.mp4` + `cam.mp4` ou um único `aula.mp4`) e mande um destes prompts:

### 1. Editar aula / vídeo longo de YouTube (`16:9` com tela + câmera separadas)
> Edite `projects/aula-01/raw/screen.mp4` e `projects/aula-01/raw/cam.mp4` usando a skill `video-editor-method`. Remova silêncios e erros de fala mantendo tela e câmera sincronizadas, use abertura e fechamento em tela cheia, bolha circular aberta durante a aula, zooms reais nos cliques principais, capítulos curtos em corte seco e gere apenas a legenda `.srt`.

### 2. Editar vídeo curto vertical (`9:16` — Reels / Shorts / TikTok)
> Edite `projects/short-01/raw/video.mp4` usando a skill `video-editor-method`. Formato 9:16 com ritmo ágil, legenda dinâmica na tela e zooms leves a cada 7 segundos.

### 3. Transformar 1 aula longa em 3 cortes verticais (`9:16`)
> Analise `projects/aula-01/work/transcript_synced.json`, escolha os 3 melhores trechos de 35 a 55 segundos com gancho forte e gere 3 cortes verticais 9:16 com legenda animada na tela.

---

## Skills complementares incluídas no setup (`--with-extra-skills`)

| Skill | Repositório | Para que serve |
| :--- | :--- | :--- |
| **video-editor-method** | *(este repositório)* | Orquestra o pipeline completo local (FFmpeg + faster-whisper + HyperFrames) |
| **claude-video (`/watch`)** | `bradautomates/claude-video` | Dá "olhos" ao agente para inspecionar o vídeo bruto e revisar o render |
| **cinematic-skills** | `AustinZ21/cinematic-skills` | Direção de câmera (`shot-director`) e parallax 3D em imagens (`still-to-film`) |
| **rea-video** | `JuneYaooo/rea-video` | Engenharia reversa de vídeos de referência (`VIDEO.md`) |
| **threejs-skills** | `CloudAI-X/threejs-skills` | Elementos e gráficos 3D em WebGL/WebGPU dentro do HyperFrames |
| **storyboard** | `matt-j-penny/storyboard` | Planeja motions como quadros estáticos revisáveis antes de animar |
| **rough-cut** | `matt-j-penny/rough-cut` | Técnicas especializadas de decupagem para talking-head |

> **Extras opcionais (avançado):**
> - **[OpenScreen](https://github.com/getopenscreen/openscreen):** gravador de tela gratuito e open-source para Mac/Windows/Linux.
> - **[RobustVideoMatting](https://github.com/PeterL1n/RobustVideoMatting):** remoção de fundo de vídeo sem chroma key (requer PyTorch/GPU).

---

## Estrutura do Repositório

```text
├── README.md                          # Guia + instruções de instalação automática por IA
├── LICENSE                            # Licença MIT
├── brand/
│   ├── piso.md                        # Piso de qualidade anti-AI-slop
│   └── channel-style.md               # Atmosferas neutras, ritmo de corte, câmera e áudio
├── scripts/
│   ├── setup.sh                       # Setup Mac/Linux (+ --with-extra-skills)
│   ├── setup.ps1                      # Setup Windows PowerShell (+ -WithExtraSkills)
│   ├── transcribe.py                  # Transcrição local word-level + silêncios
│   ├── audit_cuts.py                  # Gate de decupagem: detecta repetições e apara silêncios >= 0.38s
│   ├── apply_cuts.py                  # Cortes limpos + voz -14 LUFS + .srt sincronizado
│   ├── reframe.py                     # Recorte 16:9 → 9:16 com legendas sincronizadas
│   ├── inject_captions.py             # Injeta legendas dinâmicas no HyperFrames
│   └── check_parado.py                # Detector de trecho estático > 2s em motions
├── templates/
│   ├── youtube-16x9/index.html        # Template v2 horizontal (tela+câmera, capítulos, zooms)
│   └── shorts-9x16/index.html         # Template vertical (1080x1920)
├── skills/
│   └── video-editor-method/           # Pacote autocontido padrão Agent Skills (npx skills add)
├── .agent/skills/
│   └── video-editor-method/           # Descoberta automática no Antigravity
└── projects/                          # Seus projetos locais (ignorado no git)
```
