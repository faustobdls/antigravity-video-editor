# Antigravity Video Editor — Método 100% Local e Grátis

Um fluxo completo de edição de vídeos conduzido por IA (**100% local, sem APIs pagas, sem mensalidade e compatível com Mac, Windows e Linux**), pensado para aulas, vídeos longos de YouTube (`16:9`) e cortes verticais (`9:16`).

Combina três ferramentas gratuitas:
- **FFmpeg:** cortes limpos de silêncios/erros, normalização de voz (`-14 LUFS`) e recorte `9:16`.
- **faster-whisper (local):** transcrição palavra-por-palavra em PT-BR para remover erros de fala e gerar legendas sincronizadas.
- **HyperFrames:** zooms/punch-ins, lower-thirds, motion graphics, legendas animadas, trilha/SFX com *ducking* automático e **preview visual em timeline** pronto para uso.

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

## O que o método faz

- [x] **Vídeos longos (`16:9`)** e **vídeos curtos verticais (`9:16`)** — inclusive extraindo cortes verticais direto de uma aula longa
- [x] **Corte automático de silêncios, pausas e erros de fala** (frases repetidas, gaguejos, "ééé")
- [x] **Motions e zooms ocasionais customizáveis** guiados por [brand/channel-style.md](brand/channel-style.md)
- [x] **Música de fundo (BGM), efeitos sonoros (SFX) e mixagem automática** (*voiceover carve / ducking* para a música nunca brigar com a voz)
- [x] **Legendas opcionais:** `.srt` sincronizado para YouTube (CC) e/ou legendas dinâmicas na tela (*burned-in*)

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

Coloque seu vídeo bruto em `projects/aula-01/raw/aula.mp4` e mande um destes prompts para o agente:

### 1. Editar aula / vídeo longo de YouTube (16:9)
> Edite `projects/aula-01/raw/aula.mp4` usando a skill `video-editor-method`. Quero formato 16:9, remover silêncios e erros de fala, aplicar zooms sutis nos momentos de ênfase, colocar lower-third na abertura e gerar apenas a legenda `.srt` (sem legenda queimada na tela).

### 2. Editar vídeo curto vertical (9:16 — Reels / Shorts / TikTok)
> Edite `projects/short-01/raw/video.mp4` usando a skill `video-editor-method`. Formato 9:16 com ritmo ágil, legenda dinâmica na tela com destaque colorido e zooms leves a cada 7 segundos.

### 3. Transformar 1 aula longa em 3 cortes verticais (9:16)
> Analise `projects/aula-01/work/transcript_synced.json`, escolha os 3 melhores trechos de 35 a 55 segundos com gancho forte e gere 3 cortes verticais 9:16 com legenda animada na tela.

---

## Skills complementares incluídas no setup (`--with-extra-skills`)

| Skill | Repositório | Para que serve |
| :--- | :--- | :--- |
| **video-editor-method** | *(este repositório)* | Orquestra todo o pipeline local (FFmpeg + faster-whisper + HyperFrames) |
| **claude-video (`/watch`)** | `bradautomates/claude-video` | Dá "olhos" ao agente para inspecionar o vídeo bruto e revisar o render |
| **cinematic-skills** | `AustinZ21/cinematic-skills` | Direção de câmera (`shot-director`) e parallax 3D em imagens (`still-to-film`) |
| **rea-video** | `JuneYaooo/rea-video` | Engenharia reversa de vídeos de referência (`VIDEO.md`) |
| **threejs-skills** | `CloudAI-X/threejs-skills` | Elementos e gráficos 3D em WebGL/WebGPU dentro do HyperFrames |

---

## Estrutura do Repositório

```text
├── README.md                          # Guia + instruções de instalação automática por IA
├── LICENSE                            # Licença MIT
├── brand/
│   └── channel-style.md               # Paleta, tipografia, ritmo de corte, zooms e áudio
├── scripts/
│   ├── setup.sh                       # Setup Mac/Linux (+ --with-extra-skills)
│   ├── setup.ps1                      # Setup Windows PowerShell (+ -WithExtraSkills)
│   ├── transcribe.py                  # Transcrição local word-level + silêncios
│   ├── apply_cuts.py                  # Cortes limpos + voz -14 LUFS + .srt sincronizado
│   ├── reframe.py                     # Recorte 16:9 → 9:16 com legendas sincronizadas
│   └── inject_captions.py             # Injeta legendas dinâmicas no HyperFrames
├── templates/
│   ├── youtube-16x9/index.html        # Template horizontal (1920x1080)
│   └── shorts-9x16/index.html         # Template vertical (1080x1920)
├── skills/
│   └── video-editor-method/           # Pacote autocontido padrão Agent Skills (npx skills add)
├── .agent/skills/
│   └── video-editor-method/           # Descoberta automática no Antigravity
└── projects/                          # Seus projetos locais (ignorado no git)
```
