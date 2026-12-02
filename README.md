# LimpAttack

**RPG educativo sobre higiene, em pixel art** · Python · Pygame

[![Site e download](https://img.shields.io/badge/site-online-FBBF24?style=flat-square)](https://limpattack.vercel.app)
[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![Pygame](https://img.shields.io/badge/Pygame-2.6-3675B8?style=flat-square)](https://www.pygame.org)

> **Projeto acadêmico desenvolvido em equipe (4 pessoas), 1º lugar na banca da UNIFAFIRE.**
> Minha atuação: mecânicas de jogo, produção do trailer oficial e a [landing page](https://github.com/joaobatis1a/limpattack-landing).
> Repositório original da equipe: [guifigueireedo/limpattack](https://github.com/guifigueireedo/limpattack)

Jogo 2D inspirado em Pokémon para ensinar crianças de 6 a 10 anos sobre hábitos de higiene. A raposa Nala explora uma aldeia, conversa com os moradores e enfrenta germes em batalhas por turnos, usando o item de higiene certo contra cada um.

🔗 **Site, trailer e download:** [limpattack.vercel.app](https://limpattack.vercel.app)
📦 **Executável para Windows:** [LimpAttack.exe](https://limpattack.vercel.app/downloads/LimpAttack.exe) (64 bits, 42 MB, não precisa instalar)

![Captura de tela do LimpAttack](docs/img/preview.png)

## História

A aldeia foi tomada por germes. Kauã, a tartaruga dona de uma loja do outro lado da floresta, deixou um recado: as bactérias invadiram a loja e ele foi tentar recuperá-la. Nala segue o caminho dele e ajuda os moradores pelo caminho: o Piu precisa de um sabonete para limpar os olhos e o Bob pede uma tocha para atravessar a floresta escura. Mais adiante, ela encontra Kauã sem conseguir se mover, com o casco coberto de bactérias.

Então o vilão aparece: o **Rei Mundiça**, que usou Kauã como isca para atrair a Nala. Depois da batalha final, Kauã reconhece que precisava mudar os próprios hábitos e leva a heroína até o último mapa, onde a jornada termina.

## Como jogar

- **Exploração.** São 6 mapas em sequência, mais 5 tendas que dá para visitar no segundo mapa. O portal para o próximo mapa só abre depois que todos os germes do mapa atual são vencidos. Um contador no canto da tela mostra quantos faltam.
- **Diálogos.** Encostar em um personagem abre a conversa. O texto aparece letra por letra.
- **Itens de cura.** Ficam espalhados pelos mapas e aparecem no canto da tela depois de coletados.
- **Batalhas por turnos.** Encostar em um germe inicia a luta. A Nala tem 100 de vida. Em cada luta aparecem 4 itens de ataque: os 2 mais eficazes contra aquele germe e 2 sorteados. O dano é o dano base do item vezes a eficácia dele contra o germe (4x no item certo, 0,2x no errado). O botão "Modo Cura" troca os ataques pelos itens de cura.
- **Chefe final.** O Rei Mundiça tem 150 de vida, usa os golpes de todos os outros germes e, na primeira vez que chega a zero, recupera a vida inteira.
- **Game over.** Se a vida da Nala acabar, aperte `R` para voltar ao estado salvo na entrada do mapa.
- **Pausa.** `ESC` ou o botão de pausa abrem o menu com Continuar, Reiniciar e Fechar Jogo.
- **Tela cheia.** O jogo é desenhado em 640x480 e escalado para a tela inteira, mantendo a proporção.

### Germes

| Germe | Vida | Itens mais eficazes (4x) |
|-------|------|--------------------------|
| Cárie | 100 | Escova de Dente, Pasta de Dente |
| Mão Podre | 80 | Álcool 70%, Sabão Líquido, Sabonete |
| Caspa no Cabelo | 70 | Shampoo, Condicionador |
| Acne | 70 | Bucha, Sabonete Facial, Lenço Umidecido |
| Bactéria de Resfriado | 90 | Álcool 70% (3x) |
| Bactéria do Pé | 80 | Sabonete, Talco |
| Gordura na Pele | 70 | Sabão Líquido, Bucha, Sabonete |
| **Rei Mundiça** (chefe) | 150 | recupera a vida uma vez |

São 11 itens de ataque, com dano base de 8 a 15. Os valores estão em [`battleData.py`](battleData.py).

### Itens de cura

| Item | Vida recuperada |
|------|-----------------|
| Curativo | 15 |
| Pomada | 30 |
| Xarope | 60 |
| Chá Natural | 100 |

## Controles

| Ação | Comando |
|------|---------|
| Andar | setas ou `W` `A` `S` `D` |
| Começar o jogo | clicar em INICIAR |
| Atacar e usar itens na batalha | mouse (clique nos botões) |
| Avançar diálogo | `ENTER` ou botão "Avançar" |
| Pausar / continuar | `ESC` ou botão de pausa |
| Recomeçar depois do game over | `R` |

## Stack

- **[Python 3](https://www.python.org/)**
- **[Pygame](https://www.pygame.org/)** para janela, sprites, som e entrada
- **[PyInstaller](https://pyinstaller.org/)** para gerar o executável do Windows

## Requisitos

- Python 3.10 ou superior (testado com Python 3.12 e pygame 2.6.1)
- pygame

## Como rodar

```bash
git clone https://github.com/joaobatis1a/limpattack.git
cd limpattack
pip install pygame
python main.py
```

O jogo abre em tela cheia, na tela inicial com o botão INICIAR.

## Como gerar o executável

Na pasta do projeto, com `pygame` e `pyinstaller` instalados (`pip install pygame pyinstaller`):

```bash
pyinstaller --noconfirm --onefile --windowed --name LimpAttack --icon img/logo.ico --add-data "img;img" --add-data "sounds;sounds" --hidden-import sprites.tendas.mapa_tenda1 --hidden-import sprites.tendas.mapa_tenda2 --hidden-import sprites.tendas.mapa_tenda3 --hidden-import sprites.tendas.mapa_tenda4 --hidden-import sprites.tendas.mapa_tenda5 main.py
```

- O executável sai em `dist/LimpAttack.exe`, com a logo do jogo como ícone.
- As tendas são carregadas com `importlib`, por isso precisam do `--hidden-import`.
- Os arquivos de `img/` e `sounds/` vão dentro do executável e são encontrados pela função `resource_path` de `config.py`.
- O separador `img;img` é o do Windows. Em Linux e macOS use `img:img`.
- `build/`, `dist/` e `*.spec` estão no `.gitignore`.

## Estrutura

```
limpattack/
├── main.py              # classe Game: loop principal, mapas, tendas, HUD, pausa, game over e tela inicial
├── config.py            # constantes (resolução base, FPS, camadas) e resource_path
├── battle.py            # tela de batalha: ataques, modo cura, turno do inimigo e vitória
├── battleData.py        # germes, itens de ataque com eficácia e itens de cura
├── npcs.py              # nomes e falas dos personagens
├── sprites/
│   ├── sprites_base.py  # jogador, inimigos, NPCs, câmera e itens
│   ├── sprites_mapa1.py # um módulo por mapa (1 a 6), com o tilemap e a montagem do mapa
│   └── tendas/          # as 5 tendas do mapa 2
├── img/                 # sprites, cenários, retratos e a logo (logo.png e logo.ico)
│   ├── fonts/           # Pixelify Sans Bold e a licença dela (OFL)
│   └── titulo/          # sprites da tela inicial
├── sounds/              # trilha sonora (mp3)
└── docs/img/            # captura usada neste README
```

## Status do desenvolvimento

- ✅ Sistema de movimentação e animação
- ✅ Mapas e estrutura das fases
- ✅ Inimigos, HUD e batalhas
- ✅ Efeitos visuais, sons e músicas
- ✅ História, NPCs e diálogos
- ✅ Menu inicial e batalha final do boss
- 🚧 Implementação online, ainda em construção

## Créditos

Equipe do projeto acadêmico:

- **Arthur Guilherme**: CEO e dev full-stack
- **Guilherme Araujo**: CTO e dev back-end
- **João Batista**: designer de produto e UX/UI, mecânicas de jogo e trailer oficial
- **Pedro Bezerra**: gerente de projeto e dev front-end

A sala de créditos do último mapa também tem uma placa com o nome de **Gabriel Soares**.

A fonte da tela inicial é a [Pixelify Sans](https://fonts.google.com/specimen/Pixelify+Sans), distribuída sob a SIL Open Font License; a licença está em `img/fonts/OFL.txt`.

A sprite sheet da raposa (`img/character.png`) traz a marcação "Ripped By Dazz", ou seja, foi extraída de outro jogo por Dazz. A origem da arte original não está registrada no projeto.

## Autor

**João Batista Neto**
Desenvolvedor de Gameplay & Integração Visual

- GitHub: [@joaobatis1a](https://github.com/joaobatis1a)
- LinkedIn: [joao-batista-silva-neto](https://linkedin.com/in/joao-batista-silva-neto)
- E-mail: [profissionalba1is1a@gmail.com](mailto:profissionalba1is1a@gmail.com)

## Licença

Projeto acadêmico, livre para uso educativo. Cite a equipe original se for reaproveitar o código.
