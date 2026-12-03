# Gera as versões largas (16:9) dos fundos de batalha: o centro é a imagem
# original e as laterais são continuações em pixel art, sem emenda.
import os, sys
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame
pygame.init()

jogo, saida = sys.argv[1], sys.argv[2]

def estender(src, lado, faixas):
    """src: imagem original; lado: px a acrescentar de cada lado.
    faixas: lista de (y0, y1, borda_esq, borda_dir) em que as laterais, em vez de
    espelhar a imagem, repetem uma tira limpa da borda (para não copiar plataformas)."""
    w, h = src.get_size()
    out = pygame.Surface((w + 2 * lado, h))
    out.blit(src, (lado, 0))
    # espelha as bordas para fora (continua morros, céu e colunas)
    esq = pygame.transform.flip(src.subsurface((0, 0, lado, h)), True, False)
    dir_ = pygame.transform.flip(src.subsurface((w - lado, 0, lado, h)), True, False)
    out.blit(esq, (0, 0))
    out.blit(dir_, (w + lado, 0))
    # nas faixas com plataforma, repete a tira limpa da borda, espelhando a cada repetição
    for y0, y1, be, bd in faixas:
        for lado_x, x_src, larg, sentido in ((0, 0, be, -1), (w + lado, w - bd, bd, 1)):
            if larg <= 0:
                continue
            tira = src.subsurface((x_src, y0, larg, y1 - y0))
            espelho = pygame.transform.flip(tira, True, False)
            n = 0
            x = lado + (-larg if sentido < 0 else w)
            while (sentido < 0 and x + larg > 0) or (sentido > 0 and x < w + 2 * lado):
                out.blit(espelho if n % 2 == 0 else tira, (x, y0))
                x += sentido * larg
                n += 1
    return out

luta = pygame.image.load(os.path.join(jogo, "img/luta_bg.png"))
boss = pygame.image.load(os.path.join(jogo, "img/boss.luta.png"))
cfg_luta = [tuple(map(int, f.split(":"))) for f in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] else []
cfg_boss = [tuple(map(int, f.split(":"))) for f in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[4] else []
os.makedirs(saida, exist_ok=True)
pygame.image.save(estender(luta, 214, cfg_luta), os.path.join(saida, "luta_bg_larga.png"))
pygame.image.save(estender(boss, 107, cfg_boss), os.path.join(saida, "boss.luta_larga.png"))
print("ok")
