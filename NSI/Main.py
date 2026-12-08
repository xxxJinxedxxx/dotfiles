import pygame
pygame.init()
screen = pygame.display.set_mode((1024,960))

from Level_tile import level

clock = pygame.time.Clock()
font = pygame.font.Font(None, size=30)
zoom_factor = 2
combat_mode = False

# Tiles variable init 
tileset         = pygame.image.load("/home/archi/NSI/Assets/tileset.png").convert_alpha()
tile_size = 32
tiles_dico = {}
tiles_list = []
row_offset, col_offset = 0, 0
# Defini la liste des tiles en fonction de la tileset
for row in range(tileset.get_height()//tile_size):  
    for col in range(tileset.get_width()//tile_size):
        tiles_dico[f"tile_{row}_{col}"] = tileset.subsurface(((col * tile_size, row * tile_size), (tile_size, tile_size)))
        tiles_dico[f"tile_{row}_{col}"] = pygame.transform.scale(tiles_dico[f"tile_{row}_{col}"], (tiles_dico[f"tile_{row}_{col}"].get_width() * zoom_factor,  tiles_dico[f"tile_{row}_{col}"].get_height() * zoom_factor))
        tiles_list.append(tiles_dico[f"tile_{row}_{col}"])

# Tile functions init
def affichage_tile(tile_map, row, col):
    """Affiche une tile de la map
    Entrée :tile_map -> Tableau
            row -> Entier
            col -> Entier
    Sortie: Rect: Hitbox de la tile"""
    x = col * tile_size * zoom_factor + row_offset
    y = row * tile_size * zoom_factor + col_offset
    screen.blit(tiles_list[tile_map[row][col]], (x, y))
    return pygame.Rect(x, y, ((tiles_list[tile_map[row][col]]).get_width()), ((tiles_list[tile_map[row][col]]).get_height()))    # return False

def carte(tile_map):    
    """Affiche toute la map en fonction de la tile map donnée
    Défini les rects de chaque tile en les affichant
    Entrée : tile_map -> tableau"""
    for row in range(len(tile_map)):  
        for col in range(len(tile_map[row])):
            tiles_dico[f"tile_{row}_{col}_rect"] = affichage_tile(tile_map, row, col)
    
hard_tiles = [123]
tile_map_1 = level()



# Coin init
coin_dico = {}
coin_frames = []
for i in range(1,5):
    coin_dico[f"coin_{i}"] = pygame.image.load(f"/home/archi/NSI/Assets/coin_{i}.png")
    coin_dico[f"coin_{i}"] = pygame.transform.scale(coin_dico[f"coin_{i}"], (coin_dico[f"coin_{i}"].get_width() * zoom_factor, coin_dico[f"coin_{i}"].get_height() * zoom_factor))
    coin_frames.append(coin_dico[f"coin_{i}"])  

coin_placement = [300, 500, 400,500, 500,500]
for i in range(len(coin_placement)//2):
    coin_dico[f"coin_collision_{i}"] = False
    coin_dico[f"coin_{i}_collected"] = False
coin_dico["number_of_coins_collected"] = 0

def individual_coin(img_offset, x, y):
    i = int((time/300 + img_offset )% len(coin_frames))
    screen.blit(coin_frames[i], (x,y))
    coin_hitbox = pygame.Rect(x,y, coin_frames[i].get_width(), coin_frames[i].get_height())
    coin_collision = coin_hitbox.colliderect(player_rect)
    return coin_collision

def coins(coin_placement):
        for i in range(len(coin_placement)//2):
            if not (coin_dico[f"coin_collision_{i}"] or coin_dico[f"coin_{i}_collected"]):
                coin_dico[f"coin_collision_{i}"] = individual_coin(i % 4, coin_placement[i*2], coin_placement[i*2+1])  
            elif coin_dico[f"coin_collision_{i}"] and not coin_dico[f"coin_{i}_collected"]: 
                coin_dico["number_of_coins_collected"] += 1
                coin_dico[f"coin_{i}_collected"] = True


# Keys init
up      = pygame.K_w
down    = pygame.K_s 
right   = pygame.K_d
left    = pygame.K_a


player_img = pygame.image.load("/home/archi/NSI/Assets/players.png").convert_alpha()
player_img = player_img.subsurface((0,0),(16,16))
player_img = pygame.transform.scale(player_img, (16 * zoom_factor, 16 * zoom_factor))
player_pos = [400, 500]
player_speed = 0.8

def player_movement(tile_map):
    """Gère les mouvements du joueur
    Entrée : tile_map -> tableau
    Sortie : Player_rect -> Hitbox du joueur"""
    key_pressed = pygame.key.get_pressed()   
    up_collision, down_collision, left_collision, right_collision = player_collision(tile_map)
    
    if key_pressed[up] and not up_collision: 
            player_pos[1] -= player_speed
    
    if key_pressed[down] and not down_collision: 
            player_pos[1] += player_speed        
    
    if key_pressed[left] and not left_collision:   
            player_pos[0] -= player_speed               
    
    if key_pressed[right] and not right_collision:      
            player_pos[0] += player_speed
    
    return pygame.Rect((player_pos[0], player_pos[1]), (player_img.get_width(), player_img.get_height())) # 
 
def player_collision(tile_map):
    """Renvoie un bool pour chaque direction (haut, bas, gauche, droite)
    en fonction de si le joueur touche une "hard_tile"
    Entrée : tile_map -> tableau
    Sortie : 4 Booléens """
    row_of_player_u     = int((player_pos[1])                           // (tile_size * zoom_factor))
    row_of_player_d     = int((player_pos[1] + player_img.get_height()) // (tile_size * zoom_factor))
    col_of_player_l     = int((player_pos[0])                           // (tile_size * zoom_factor))  
    col_of_player_r     = int((player_pos[0] + player_img.get_width())  // (tile_size * zoom_factor)) 
     
    up_collision, down_collision, left_collision ,right_collision = False, False, False, False   
    
    for elem in hard_tiles:
        # Check upwards
        if elem == tile_map[row_of_player_d - 1][col_of_player_l] or elem == tile_map[row_of_player_d - 1][col_of_player_r]:  
            up_collision    = player_rect.colliderect(tiles_dico[f"tile_{row_of_player_d - 1}_{col_of_player_l}_rect"]) or player_rect.colliderect(tiles_dico[f"tile_{row_of_player_d - 1}_{col_of_player_r}_rect"])
        
        # Check downwards
        if elem == tile_map[row_of_player_u + 1][col_of_player_l] or elem == tile_map[row_of_player_u + 1][col_of_player_r]:  
            down_collision  = player_rect.colliderect(tiles_dico[f"tile_{row_of_player_u + 1}_{col_of_player_l}_rect"]) or player_rect.colliderect(tiles_dico[f"tile_{row_of_player_u + 1}_{col_of_player_r}_rect"])
        
        # Check left
        if elem == tile_map[row_of_player_u][col_of_player_r - 1] or elem == tile_map[row_of_player_d][col_of_player_r - 1]:  
            left_collision  = player_rect.colliderect(tiles_dico[f"tile_{row_of_player_u}_{col_of_player_r - 1}_rect"]) or player_rect.colliderect(tiles_dico[f"tile_{row_of_player_d}_{col_of_player_r - 1}_rect"])
        
        # Check right
        if elem == tile_map[row_of_player_u][col_of_player_l + 1] or elem == tile_map[row_of_player_d][col_of_player_l + 1]:  
            right_collision = player_rect.colliderect(tiles_dico[f"tile_{row_of_player_u}_{col_of_player_l + 1}_rect"]) or player_rect.colliderect(tiles_dico[f"tile_{row_of_player_d}_{col_of_player_l + 1}_rect"])  
    
    return up_collision, down_collision, left_collision ,right_collision   
                  



# Cards varibale init
cards_dico = {}
number_of_cards = 3
for i in range(6):
    cards_dico[f"card_{i}"]         = pygame.image.load(f"/home/archi/NSI/Assets/card{i}.png").convert_alpha()
    cards_dico[f"card_{i}_zoomed"]  = pygame.transform.scale(cards_dico[f"card_{i}"], (cards_dico[f"card_{i}"].get_width() * 1.5, cards_dico[f"card_{i}"].get_height() * 1.5))
card_size = cards_dico[f"card_{i}"].get_width()



running = True 
while running:
    screen.fill((255,255,255))
    width = (pygame.display.get_surface()).get_width()
    height = (pygame.display.get_surface()).get_height()
    mpos = pygame.mouse.get_pos()
    time = pygame.time.get_ticks()


  

    # if player_pos[0] < 300:
    #     row_offset += player_speed/2
    #     player_pos[0] += player_speed
    # elif player_pos[0] > 600:
    #     row_offset -= player_speed/2
    #     player_pos[0] -= player_speed 
    # elif player_pos[1] < 300:
    #     col_offset -= player_speed/2
    #     player_pos[1] += player_speed        
    # elif player_pos[1] > 700:
    #     col_offset += player_speed/2
    #     player_pos[1] -= player_speed



   
     
    
    
    # Cards
    if combat_mode: # Pour pouvoir l'afficher ou pas  
        # Calcul les coordonnés pour que les cartes soit bien centrés 
        x_cards = [width//2 - (140 * (i + 1)) + (70 * abs(number_of_cards % 2 - 1 )) - 60  for i in range(-number_of_cards // 2, number_of_cards // 2)]
        for i in range(number_of_cards):  
            card_is_holded = pygame.mouse.get_pressed()[0] and cards_dico[f"cards_{i}_collision"]
            if card_is_holded == True:
                if x_diff == 0: # Pour qu'il ne soit pas recalculer à chaque
                    x_diff = mpos[0] - (cards_dico[f"cards_{i}_hitbox"]).x # Calcul l'endroit ou la souris "prend" la carte
                    y_diff = mpos[1] - (cards_dico[f"cards_{i}_hitbox"]).y # pour pouvoir bouger la carte ensuite
                    card_holded = i
                x_cards[card_holded] = (mpos[0] - x_diff)   # Défini les coordonées pour la carte  
                y_cards[card_holded] = (mpos[1] - y_diff)   # qui bouge en fonction de x_diff et y_diff
            else:     
                y_cards = [500] * number_of_cards # Défini la cordonnées y (à changer en fonction de l'affichage du combat)
                if not pygame.mouse.get_pressed()[0]:
                    x_diff = 0 # Reset x_diff quand la carte est relaché 

            # Hitbox (Rect)
            cards_dico[f"cards_{i}_hitbox"]    = pygame.Rect(x_cards[i], y_cards[i], cards_dico[f"card_{i}"].get_width(), cards_dico[f"card_{i}"].get_height())
            # Bool pour savoir si la souris passe au dessus de la carte
            cards_dico[f"cards_{i}_collision"] = cards_dico[f"cards_{i}_hitbox"].collidepoint(mpos) 
            # Affiche la carte zoomée ou pas en fonction de la souris  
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
            if event.key == pygame.K_m:
                combat_mode = not combat_mode
            if event.key == pygame.K_LSHIFT:
                player_speed = 1.6
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LSHIFT:
                player_speed = 0.8


    
        
    carte(tile_map_1) # Affiche la map
    player_rect = player_movement(tile_map_1) # Gere le mouvement du joueur et defini sa hitbox
    screen.blit(player_img, (player_pos[0], player_pos[1])) # Affiche le joueur
    coins(coin_placement) # Affiche les pièces 
    number_of_coins_collected_text = font.render(str(coin_dico["number_of_coins_collected"]), True, (0,0,0)) 
    screen.blit(number_of_coins_collected_text, (100,100)) # Affiche le nombre de pièces colléctés 

    pygame.display.flip()
    clock.tick(60)



pygame.quit()