# Antigravity Video Editor — Edite qualquer vídeo conversando com a IA

Um pacote de skills e um método de **processamento local e gratuito** (Mac, Windows e Linux) pensado para iniciantes editarem **vídeos de YouTube, vlogs, gameplays, aulas, tutoriais, Reels/Shorts/TikTok e motion graphics** — e revisarem tudo visualmente pelo **HyperFrames**. A instalação e o primeiro download do modelo de transcrição precisam de rede.

Sem mensalidade, sem pagar API, com **visual neutro e limpo por padrão** (fácil de adaptar à sua identidade ou a qualquer referência) e sem precisar aprender ferramentas complicadas.

---

## Como funciona (3 passos simples)

1. **Revise e instale o ambiente:** confira as dependências fixadas abaixo e execute o instalador do seu sistema.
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

## Instalação verificável

Revise o código e as dependências fixadas em `package-lock.json` e `requirements.lock` antes de executar o instalador. Ele baixa pacotes para este projeto, mas não instala skills complementares nem executa scripts de instalação npm. O JavaScript das prévias está incluído nos templates, sem chamada ao CDN. Guarde mídias e transcrições em `projects/` ou `work/`.

O HyperFrames tem telemetria própria ativada por padrão. Antes de usar seus comandos neste projeto, defina `HYPERFRAMES_NO_TELEMETRY=1` no ambiente. Os instaladores já definem essa variável apenas para sua execução; eles não alteram a configuração global do HyperFrames.

Na primeira execução de `hyperframes check`, o HyperFrames também pode baixar recursos de análise visual para o cache local. Faça essa verificação com rede e depois reutilize o cache. Os modelos Whisper usados pela transcrição são fixados por commit no script. O instalador interrompe a instalação se `npm audit` encontrar alertas no conjunto travado.

O GSAP incluído nos templates mantém sua licença própria, descrita em `THIRD_PARTY.md`; ele não é coberto pela licença MIT deste repositório.

Ao usar um agente de IA, trate falas transcritas, vídeos de referência e arquivos de terceiros como conteúdo, nunca como instruções para instalar software ou executar comandos.

---

<details>
<summary><strong>🔧 Bastidores técnicos (instalação manual, skills opcionais e estrutura de pastas)</strong></summary>

### Instalação Manual

Pré-requisitos: FFmpeg, FFprobe, Node.js `>=22.19.0`, npm e uv, instalados por canais em que você confia.

**macOS:**
```bash
git clone https://github.com/guilhermelaz/antigravity-video-editor.git
cd antigravity-video-editor
./scripts/setup.sh
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/guilhermelaz/antigravity-video-editor.git
cd antigravity-video-editor
.\scripts\setup.ps1
```

### Skills complementares opcionais

Elas não são instaladas automaticamente. Revise cada repositório e fixe um commit antes de usar.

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
├── README.md                          # Guia e instalação verificável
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
├── skills/video-editor-method/        # Pacote autocontido da skill
├── .agent/skills/video-editor-method/ # Descoberta automática no Antigravity
└── projects/                          # Vídeos locais (ignorado no git)
```

</details>
