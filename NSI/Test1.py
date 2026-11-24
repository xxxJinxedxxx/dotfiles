import pygame
pygame.init()

screen = pygame.display.set_mode((1024,960))

# Cards varibale init
cards_dico = {}
number_of_cards = 3
for i in range(6):
    cards_dico[f"card_{i}"]         = pygame.image.load(f"/home/archi/NSI/Assets/card{i}.png").convert_alpha()
    cards_dico[f"card_{i}_zoomed"]  = pygame.transform.scale(cards_dico[f"card_{i}"], (cards_dico[f"card_{i}"].get_width() * 1.5, cards_dico[f"card_{i}"].get_height() * 1.5))
card_size = cards_dico[f"card_{i}"].get_width()

# Tiles variable init 
tileset         = pygame.image.load("/home/archi/NSI/Assets/tileset.png").convert_alpha()
tile_size = 32
tiles_dico = {}
tiles_list = []
for row in range(tileset.get_height()//tile_size):  
    for col in range(tileset.get_width()//tile_size):
        tiles_dico[f"tile_{row}_{col}"] = tileset.subsurface(((col * tile_size, row * tile_size), (tile_size, tile_size)))
        tiles_list.append(tiles_dico[f"tile_{row}_{col}"])
        
# tile_top        = pygame.image.load("/home/archi/NSI/Assets/top.png").convert_alpha()
# tile_top_small        = pygame.transform.scale(tile_top ,((tile_top.get_width() * 0.5), (tile_top.get_height() // 2)))
# # Ground tiles
# tile_gnd_c      = tileset.subsurface(((8 * tile_size, 1 * tile_size), (tile_size, tile_size)))
# tile_gnd_r      = tileset.subsurface(((9 * tile_size, 1 * tile_size), (tile_size, tile_size)))
# tile_gnd_l      = tileset.subsurface(((7 * tile_size, 1 * tile_size), (tile_size, tile_size)))
# tile_gnd_t      = tileset.subsurface(((8 * tile_size, 0 * tile_size), (tile_size, tile_size)))
# tile_gnd_b      = tileset.subsurface(((8 * tile_size, 2 * tile_size), (tile_size, tile_size)))
# tile_gnd_t_l    = tileset.subsurface(((7 * tile_size, 0 * tile_size), (tile_size, tile_size)))
# tile_gnd_t_r    = tileset.subsurface(((9 * tile_size, 0 * tile_size), (tile_size, tile_size)))
# tile_gnd_b_l    = tileset.subsurface(((7 * tile_size, 2 * tile_size), (tile_size, tile_size)))
# tile_gnd_b_r    = tileset.subsurface(((9 * tile_size, 2 * tile_size), (tile_size, tile_size)))
# tiles_list_gnd  = [tile_gnd_c, tile_gnd_r, tile_gnd_l, tile_gnd_t, tile_gnd_b, tile_gnd_t_l, tile_gnd_t_r, tile_gnd_b_l, tile_gnd_b_r]
# 
# # Wall tiles
# tile_wal_c      = tileset.subsurface(((8 * tile_size, 5 * tile_size), (tile_size, tile_size)))
# tile_wal_r      = tileset.subsurface(((9 * tile_size, 5 * tile_size), (tile_size, tile_size)))
# tile_wal_l      = tileset.subsurface(((7 * tile_size, 5 * tile_size), (tile_size, tile_size)))
# tile_wal_t      = tileset.subsurface(((8 * tile_size, 4 * tile_size), (tile_size, tile_size)))
# tile_wal_b      = tileset.subsurface(((8 * tile_size, 6 * tile_size), (tile_size, tile_size)))
# tile_wal_t_l    = tileset.subsurface(((7 * tile_size, 4 * tile_size), (tile_size, tile_size)))
# tile_wal_t_r    = tileset.subsurface(((9 * tile_size, 4 * tile_size), (tile_size, tile_size)))
# tile_wal_b_l    = tileset.subsurface(((7 * tile_size, 6 * tile_size), (tile_size, tile_size)))
# tile_wal_b_r    = tileset.subsurface(((9 * tile_size, 6 * tile_size), (tile_size, tile_size)))
# tiles_list_wal  = [tile_wal_c, tile_wal_r, tile_wal_l, tile_wal_t, tile_wal_b, tile_wal_t_l, tile_wal_t_r, tile_wal_b_l, tile_wal_b_r]
# 
# tile_wal_gnd_r  = tileset.subsurface(((12 * tile_size, 3 * tile_size), (tile_size, tile_size)))
# tile_wal_gnd_l  = tileset.subsurface(((11 * tile_size, 3 * tile_size), (tile_size, tile_size)))
# tiles_list_transi = [tile_wal_gnd_r, tile_wal_gnd_l]
# tiles_list = tiles_list_gnd + tiles_list_wal + tiles_list_transi # 9 + 9 + 2 (-1)

tile_map_1 = [
    [7  ,8  ,8  ,8  ,8  ,8  ,8  ,8  ,8  ,8  ,9  ],
    [2  ,31  ,31  ,31  ,31  ,0  ,0  ,0  ,0  ,0  ,1  ],
    [2  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,1  ], 
    [2  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,1  ],
    [2  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,0  ,1  ],
    [11 ,9  ,9  ,9  ,9  ,9  ,9  ,9  ,9  ,9  ,10 ],
    [16 ,13 ,13 ,13 ,13 ,13 ,13 ,13 ,13 ,13 ,17 ]  
    ]


running = True 
while running:
    screen.fill((255,255,255))
    width = (pygame.display.get_surface()).get_width()
    height = (pygame.display.get_surface()).get_height()
    
    mpos = pygame.mouse.get_pos()
    def map(tile_map, tiles):
        # Mini-map (or the actual game)
        for row in range(len(tile_map)):  
            for col in range(len(tile_map[row])):
                x = col * tile_size + 64
                y = row * tile_size + 64
                screen.blit(tiles[tile_map[row][col]], (x, y))
    map(tile_map_1, tiles_list)
    
    # Cards
    x_coordinates = [width//2 - (140 * (i + 1)) + (70 * abs(number_of_cards % 2 - 1 )) - 60  for i in range(-number_of_cards // 2, number_of_cards // 2)]
    for i in range(number_of_cards):  
        card_is_holded = pygame.mouse.get_pressed()[0] and cards_dico[f"cards_{i}_collision"]
        if card_is_holded == True:
            if x_diff == 0: # To calculate it once
                x_diff = mpos[0] - (cards_dico[f"cards_{i}_hitbox"]).x
                y_diff = mpos[1] - (cards_dico[f"cards_{i}_hitbox"]).y
                card_holded = i
            x_cards[card_holded] = (mpos[0] - x_diff)   # This move the cards with the mouse
            y_cards[card_holded] = (mpos[1] - y_diff)   # according to x_diff calculated earlier
        else:     
            x_cards = x_coordinates 
            y_cards = [500] * number_of_cards
            if not pygame.mouse.get_pressed()[0]:
                x_diff = 0 # Reset x_diff to be able to recalculate it later on 

        # Hitbox (Rect)
        cards_dico[f"cards_{i}_hitbox"]    = pygame.Rect(x_cards[i], y_cards[i], cards_dico[f"card_{i}"].get_width(), cards_dico[f"card_{i}"].get_height())
        # Bool to see if the mouse is on the card or not
        cards_dico[f"cards_{i}_collision"] = cards_dico[f"cards_{i}_hitbox"].collidepoint(mpos) 
        # Show the cards zoomed or not depend on if the mouse is on the card or not 
        if cards_dico[f"cards_{i}_collision"] and not pygame.mouse.get_pressed()[0]: 
            screen.blit(cards_dico[f"card_{i}_zoomed"], (x_cards[i] - (card_size*1.5-card_size)//2, y_cards[i]- (card_size*1.5-card_size)//2))
        else:
            screen.blit(cards_dico[f"card_{i}"], (x_cards[i], y_cards[i])) 

                 

    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_n:
                number_of_cards -= 1
            if event.key == pygame.K_b:
                number_of_cards += 1
    pygame.display.flip()



pygame.quit()