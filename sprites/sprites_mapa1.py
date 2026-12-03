import pygame
from config import *
from battleData import *
from sprites.sprites_base import *
from npcs import npcs_data
import random

# este arquivo define o mapa 1 e os sprites especificos desse mapa
# tilemap contem a representacao do mapa usando caracteres
# create_tiled_map instancia os sprites de acordo com o tilemap
# classes como House, Cerca, BigTree, Arbs, Espan, Poco, Sacos, Wind, Toco e NPC3 representam objetos e npcs do mapa 1
# comentarios em minusculo e sem acento para facilitar entendimento

tilemap = [ #40x30
    'MTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTT',
    'M.............................u.....,,Np',
    'M............o................u.....,..t',
    'M.............................u...,,,..M',
    'M.................................,....M',
    'M...............o.................,.U..M',
    'M.................................,....M',
    'M.................................,....M',
    'M..WH................WH........uuu3uuuuM',
    'M....,...WH............,...WH.....,....M',
    'M....,.....,...........,.....,....,....M',
    'M....,.....G...........,.....,....,....M',
    'M....,.....,...........,.....,....,....M',
    'M....,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,....M',
    'M....,.....,.....,.....,.....,.........M',
    'M....,.....,.....,.....,.....,.........M',
    'M....,.....,.....,.....,.....,.........M',
    'M....,.....,.....,.....,.....,.........M',
    'M....,.....,.....,.....,.....,.........M',
    'M....,..e..,..e..,..e..,..e..,.........M',
    'M....,.....,.....,.....,.....,.........M',
    'M....,.....,.....,.....,.....,.........M',
    'M..Ch9hF.Ch9hF...,...Ch9hF.Ch9hF.......M',
    'M..cYYYf.cYYYf...,...cYYYf.cYYYf.......M',
    'M..jS..i.jaaai1..Ç,.2jaaai.jS..i.......M',
    'M..j...iUjaaai...,ç..jaaai.j...i.......M',
    'M..JDDDI.JDDDI.......JDDDI.JDDDI.......M',
    'M..LlllK.LlllK.......LlllK.LlllK.......M',
    'M................U.....................M',
    'MttttttttttttttttttttttttttttttttttttttM',
]

def create_tiled_map(game, mapa_atual_index, mapas_visitados, fases, enemies, itens_cura):
    if not hasattr(game, 'mapa1_state'):
        game.mapa1_state = {
            'npc3_estado': 'bloqueando',
            'npc3_moved': False,
            'npc3_pos': None,
            'sabonete_coletado': False
        }
    for i, row in enumerate(tilemap):
        for j, column in enumerate(row):
            Ground(game, j, i)
            if column == ",":
                Ground2(game, j, i)
            if column == "N":
                Ground2(game, j, i)
                if not mapas_visitados[mapa_atual_index]:
                    game.player = Player(game, 5, 10)
                else:
                    game.player = Player(game, j, i)
                    Ground2(game, j, i)
            if column == "E" and fases[mapa_atual_index]:
                enemy_names = [k for k in enemies.keys() if k != "Rei Mundiça"]
                enemy_name = escolher_germe(enemy_names, len(game.enemy))
                game.battle_enemy = Enemy(game, j, i, enemy_name)
            if column == "t":
                Tree1(game, j, i)
            if column == "T":
                Tree2(game, j, i)
            if column == "M":
                Tree3(game, j, i)
            if column == "p":
                ClosedPortal(game, j, i)
            if column == "p" and len(game.enemy) == 0:
                Portal(game, j, i)
            if column == "H":
                House(game, j, i)
            if column == "C":
                Cerca(game, j, i, 1066, 1126)
            if column == "h":
                Cerca(game, j, i, 1098, 1126)
            if column == "9":
                Cerca(game, j, i, 1098, 1126)
                Ground2(game, j, i)
            if column == "F":
                Cerca(game, j, i, 1130, 1126)
            if column == "c":
                Cerca(game, j, i, 1066, 1158)
            if column == "Y":
                Cerca(game, j, i, 1098, 1158)
            if column == "f":
                Cerca(game, j, i, 1130, 1158)
            if column == "j":
                Cerca(game, j, i, 1066, 1190)
            if column == "i":
                Cerca(game, j, i, 1130, 1190)
            if column == "J":
                Cerca(game, j, i, 1066, 1222)
            if column == "D":
                Cerca(game, j, i, 1098, 1222)
            if column == "I":
                Cerca(game, j, i, 1130, 1222)
            if column == "L":
                Cerca(game, j, i, 1066, 1254)
            if column == "l":
                Cerca(game, j, i, 1098, 1254)
            if column == "K":
                Cerca(game, j, i, 1130, 1254)
            if column == "o":
                BigTree(game, j, i)
            if column == "a":
                Arbs(game, j, i)
            if column == "e":
                Espan(game, j, i)
            if column == "Ç":
                Poco(game, j, i)
                Ground2(game, j, i)
            if column == "ç":
                Poco2(game, j, i)
                Ground2(game, j, i)
            if column == "S":
                Sacos(game, j, i)
            if column == "W":
                Wind(game, j, i)
            if column == "u":
                Toco(game, j, i)
            if column == "U":
                pos = (j, i)
                if not hasattr(game, 'itens_cura_coletados'):
                    game.itens_cura_coletados = set()
                if pos not in game.itens_cura_coletados:
                    item_cura = random.choices(itens_cura, weights=[60, 30, 8, 2])[0]
                    ItemCuraSprite(game, j, i, item_cura)
            if column == "1":
                NPC(game, j, i, symbol="A")
            if column == "2":
                NPC2(game, j, i, symbol="B")
            if column == "3":
                Ground2(game, j, i)
                npc3_x, npc3_y = j, i
                if game.mapa1_state['npc3_moved'] and game.mapa1_state['npc3_pos']:
                    npc3_x, npc3_y = game.mapa1_state['npc3_pos']
                npc3 = NPC3(game, npc3_x, npc3_y, symbol="C")
                npc3.estado = game.mapa1_state['npc3_estado']
                npc3.moved = game.mapa1_state['npc3_moved']
                if npc3.moved:
                    try:
                        npc3.remove(game.blocks)
                    except Exception:
                        pass
                game.npc3_ref = npc3
            if column == "B":
                if not game.mapa1_state['sabonete_coletado'] and 'sabonete' not in getattr(game, 'inventario_chave', []):
                    Sabonete(game, j, i)
            if column == "G":
                NPC10(game, j, i, symbol="Q")
                Ground2(game, j, i)

    mapas_visitados[mapa_atual_index] = True

# classe para criar as casas no mapa
class House(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        # Cria o tronco (colide)
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        # Dimensões reais do tronco
        casab_w, casab_h = 159, 188
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(518, 3242, casab_w, casab_h, bg_colors)
        self.rect = self.image.get_rect()
        # Centraliza o tronco no tile e alinha a base
        self.rect.x = self.x + (TILESIZE // 2) - (casab_w // 2)
        self.rect.y = self.y + TILESIZE - casab_h  # base do tronco alinhada ao chão do tile

        self.copa = HouseCopa(game, x, y, self.rect)

class HouseCopa(pygame.sprite.Sprite):
    def __init__(self, game, x, y, casab_rect):
        self.game = game
        self._layer = UP_LAYER  # Fica acima do player
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)
        # Dimensões reais da copa
        casacopa_w, casacopa_h = 159, 52
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(518, 3189, casacopa_w, casacopa_h, bg_colors)
        self.rect = self.image.get_rect()
        # Centraliza a copa em relação ao tronco (ajuste fino se necessário)
        self.rect.centerx = casab_rect.centerx   # ajuste para -4, 0, +4 conforme visualização
        self.rect.bottom = casab_rect.top

class Cerca(pygame.sprite.Sprite):
    def __init__(self, game, x, y, sprite_sheet_x, sprite_sheet_y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        # Usa os argumentos para pegar o sprite correto
        self.image = self.game.terrain_spritesheet.get_sprite(sprite_sheet_x, sprite_sheet_y, self.width, self.height, bg_colors)
        
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

# class CercaTop1(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066, 1126, self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaTop2(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*1), 1126, self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaTop3(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*2), 1126, self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# # classes para criar as cercas do meio do mapa
# class CercaTopMid1(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066, 1126+(TILESIZE*1), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaTopMid2(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*1), 1126+(TILESIZE*1), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaTopMid3(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*2), 1126+(TILESIZE*1), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# # classes para criar as cercas inferiores do mapa
# class CercaMid1(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066, 1126+(TILESIZE*2), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaMid2(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*2), 1126+(TILESIZE*2), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# # classes para criar as cercas na parte inferior do mapa
# class CercaBotMid1(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066, 1126+(TILESIZE*3), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaBotMid2(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*1), 1126+(TILESIZE*3), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaBotMid3(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*2), 1126+(TILESIZE*3), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaBot1(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066, 1126+(TILESIZE*4), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaBot2(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*1), 1126+(TILESIZE*4), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# class CercaBot3(pygame.sprite.Sprite):
#     def __init__(self, game, x, y):
#         self.game = game
#         self._layer = BLOCK_LAYER
#         self.groups = self.game.all_sprites, self.game.blocks
#         pygame.sprite.Sprite.__init__(self, self.groups)
#         self.x = x * TILESIZE
#         self.y = y * TILESIZE
#         self.width = TILESIZE
#         self.height = TILESIZE
#         bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
#         self.image = self.game.terrain_spritesheet.get_sprite(1066+(TILESIZE*2), 1126+(TILESIZE*4), self.width, self.height, bg_colors)
#         self.rect = self.image.get_rect()
#         self.rect.x = self.x
#         self.rect.y = self.y

# classe para criar arvores grandes no mapa
class BigTree(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        # Cria o tronco (colide)
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        # Dimensões reais do tronco
        tronco_w, tronco_h = 80, 39
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(1712, 1534, tronco_w, tronco_h, bg_colors)
        self.rect = self.image.get_rect()
        # Centraliza o tronco no tile e alinha a base
        self.rect.x = self.x + (TILESIZE // 2) - (tronco_w // 2)
        self.rect.y = self.y + TILESIZE - tronco_h  # base do tronco alinhada ao chão do tile

        # Cria a copa (não colide, camada acima do player)
        self.copa = BigTreeCopa(game, x, y, self.rect)

class BigTreeCopa(pygame.sprite.Sprite):
    def __init__(self, game, x, y, tronco_rect):
        self.game = game
        self._layer = UP_LAYER  # Fica acima do player
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)
        # Dimensões reais da copa
        copa_w, copa_h = 111, 119
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(1685, 1414, copa_w, copa_h, bg_colors)
        self.rect = self.image.get_rect()
        # Centraliza a copa em relação ao tronco (ajuste fino se necessário)
        self.rect.centerx = tronco_rect.centerx + -12  # ajuste para -4, 0, +4 conforme visualização
        self.rect.bottom = tronco_rect.top

# classe para criar arbustos no mapa
class Arbs(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(1034, 1382, self.width, self.height, bg_colors)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

# classe para criar espinhos no mapa
class Espan(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(1034, 1414, self.width, 64, bg_colors)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

# classe para criar poços no mapa
class Poco(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(1162, 1350, 64, 64, bg_colors)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

# classe para criar poços duplos no mapa
class Poco2(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(1226, 1382, self.width, self.height, bg_colors)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

# classe para criar sacos no mapa
class Sacos(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(2324, 1862, 96, 64, bg_colors)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

# classe para criar vento no mapa
class Wind(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        bg_colors = [CHARACTER_BG, ENEYMY_BG, TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(550, 3114, self.width, self.height, bg_colors)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

# classe para criar tocos no mapa
class Toco(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        bg_colors = [TERRAIN_BG]
        self.image = self.game.terrain_spritesheet.get_sprite(582, 4722, self.width, self.height, bg_colors)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

# classe para criar o NPC3 no mapa
class NPC3(pygame.sprite.Sprite):
    def __init__(self, game, x, y, symbol="3"):
        self.game = game
        self.symbol = symbol
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        self.spritesheet = Spritesheet(resource_path("img/piu.png"))
        self.image = self.spritesheet.get_sprite(1, 1, 23, 25, [])
        self.image.set_colorkey((160, 192, 144))
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
        self.estado = 'bloqueando'
        self.portal_pos = (x, y)
        self.moved = False

class NPC10(pygame.sprite.Sprite):
    def __init__(self, game, x, y, symbol="Q"):
        self.game = game
        self.symbol = symbol
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE
        self.height = TILESIZE
        # carrega a spritesheet do npc
        self.spritesheet = Spritesheet(resource_path("img/nhoca.png"))
        self.image = self.spritesheet.get_sprite(1, 1, 24, 24, [])
        self.image.set_colorkey((0, 176, 0))
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

    def update(self):
        pass