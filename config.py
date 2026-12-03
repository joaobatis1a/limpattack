import os
import sys
import random

# Modo de gravação do trailer: ligado só com a variável de ambiente
# LIMPATTACK_TRAILER=1. Sem ela, o jogo funciona exatamente como sempre.
TRAILER = os.environ.get("LIMPATTACK_TRAILER") == "1"

BASE_WIN_WIDTH = 1708/2 if TRAILER else 1280/2 #854 no trailer (16:9), 640 no jogo
BASE_WIN_HEIGHT = 960/2#480
MENU_OVERLAY_COLOR = (0, 0, 0, 170)

# a batalha continua desenhada em 640x480, centralizada na tela larga do trailer
BATTLE_WIDTH = 640
BATTLE_OFFSET_X = int(BASE_WIN_WIDTH - BATTLE_WIDTH) // 2

TILESIZE = 32
FPS = 30

UP_LAYER = 5
PLAYER_LAYER = 4
MID_LAYER = 3
BLOCK_LAYER = 2
GROUND_LAYER = 1
DOWN_LAYER = 0

PLAYER_SPEED = 8

RED = (255,0,0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
GRAY = (200, 200, 200)
LIGHT_ORANGE = (255, 204, 102)
CHARACTER_BG = (184, 200, 168)
ENEYMY_BG = (0, 0, 0)
TERRAIN_BG = (0, 0, 0)

fases = [True, True, True, True, True, True]

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


# ---------------------------------------------------------------------------
# Controles do modo de gravação. Só valem com LIMPATTACK_TRAILER=1.
# Listas são separadas por vírgula, com os nomes exatos do jogo.
# ---------------------------------------------------------------------------

def _trailer_lista(nome):
    if not TRAILER:
        return []
    valor = os.environ.get(nome, "")
    return [parte.strip() for parte in valor.split(",") if parte.strip()]

def _trailer_int(nome):
    if not TRAILER:
        return None
    try:
        return int(os.environ.get(nome, ""))
    except ValueError:
        return None

# escala da janela de gravação (2 = 1708x960, pixels perfeitos)
TRAILER_ESCALA = _trailer_int("LIMPATTACK_ESCALA") or 2
# germes dos inimigos de cada mapa, na ordem do mapa (de cima para baixo, da esquerda para a direita)
TRAILER_GERMES = _trailer_lista("LIMPATTACK_GERMES")
# os 4 itens de ataque oferecidos em toda batalha, nesta ordem
TRAILER_ITENS = _trailer_lista("LIMPATTACK_ITENS")
# golpes do Rei Mundiça, em sequência (repete do início quando acaba)
TRAILER_REI_GOLPES = _trailer_lista("LIMPATTACK_REI_GOLPES")
# itens de cura no inventário logo no começo
TRAILER_CURAS = _trailer_lista("LIMPATTACK_CURAS")
# mapa inicial (1 a 6) e vida inicial da Nala
TRAILER_MAPA = _trailer_int("LIMPATTACK_MAPA")
TRAILER_VIDA = _trailer_int("LIMPATTACK_VIDA")
# 1 = os germes e o Rei nunca desviam
TRAILER_SEM_DESVIO = TRAILER and os.environ.get("LIMPATTACK_SEM_DESVIO") == "1"

def escolher_germe(nomes, ordem):
    """Germe do inimigo número `ordem` do mapa: sorteado no jogo, fixo no trailer se pedido."""
    if TRAILER_GERMES:
        nome = TRAILER_GERMES[ordem % len(TRAILER_GERMES)]
        if nome in nomes:
            return nome
        print(f"[trailer] germe desconhecido: {nome!r}; sorteando")
    return random.choice(nomes)
