import pygame

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((1024,960))
font=pygame.font.Font(None, size=30)
zoom_factor = 2
# Keys init
up      = pygame.K_w
down    = pygame.K_s 
right   = pygame.K_d
left    = pygame.K_a

# Coin init
coin_dico = {}
coin_frames = []
for i in range(1,5):
    coin_dico[f"coin_{i}"] = pygame.image.load(f"/home/archi/NSI/Assets/coin_{i}.png")
    coin_dico[f"coin_{i}"] = pygame.transform.scale(coin_dico[f"coin_{i}"], (coin_dico[f"coin_{i}"].get_width() * zoom_factor, coin_dico[f"coin_{i}"].get_height() * zoom_factor))
    coin_frames.append(coin_dico[f"coin_{i}"])  
coin_collision_1 = False
coin_collision_2 = False
coin_collision_3 = False
number_of_coins_collected = 0


combat_mode = False

player_img = pygame.image.load("/home/archi/NSI/Assets/players.png").convert_alpha()
player_img = player_img.subsurface((0,0),(16,16))
player_img = pygame.transform.scale(player_img, (16 * zoom_factor, 16 * zoom_factor))
player_pos = [400, 500]
player_speed = 0.4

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
        tiles_dico[f"tile_{row}_{col}"] = pygame.transform.scale(tiles_dico[f"tile_{row}_{col}"], (tiles_dico[f"tile_{row}_{col}"].get_width() * zoom_factor,  tiles_dico[f"tile_{row}_{col}"].get_height() * zoom_factor))
        
        tiles_list.append(tiles_dico[f"tile_{row}_{col}"])
        

tile_map_1 = [
    [123, 123, 123 , 123 , 123, 123 , 123 , 123 , 123 , 123 , 123 , 123 , 123 , 123 , 123 ],
    [123, 123, 26, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 25, 123 ],
    [123, 123, 27, 13, 13, 13, 20, 15, 16, 19, 13, 13, 13, 24, 123 ],
    [123, 123, 27, 13, 13, 13, 20, 17, 18, 19, 13, 13, 13, 24, 123 ],
    [123, 123, 27, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 24, 123 ],
    [14, 123, 27, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 24, 123 ],
    [14, 14, 27, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 24, 123 ],
    [14, 14, 27, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 24, 123 ],
    [14, 14, 28, 22, 22, 22, 22, 22, 22, 22, 22, 22, 22, 23, 123 ],
    [123, 123, 123, 123, 14, 123, 14, 14, 14, 14, 123, 14, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],
    [123, 123, 123, 123, 123, 123, 123, 14, 123, 123, 123, 123, 123, 123, 123],


]


running = True 
while running:
    screen.fill((255,255,255))
    width = (pygame.display.get_surface()).get_width()
    height = (pygame.display.get_surface()).get_height()
    mpos = pygame.mouse.get_pos()
    time = pygame.time.get_ticks()

    
    player_rect = pygame.Rect((player_pos[0], player_pos[1]), (player_img.get_width(), player_img.get_height()))
    def player(img):
        key_pressed = pygame.key.get_pressed()

        row_of_player_u = int((player_pos[1]) // (tile_size * zoom_factor) - 1)
        row_of_player_d = int((player_pos[1] + img.get_height()) // (tile_size * zoom_factor) - 1)

        col_of_player_l = int((player_pos[0]) // (tile_size * zoom_factor) - 1)
        col_of_player_r = int((player_pos[0] + img.get_width()) // (tile_size * zoom_factor) - 1)

        if key_pressed[up] and player_pos[1] > 0: # Si la touche est pressé et si le joueur ne sors pas de l'écran (enlevable si la carte a des murs tout autour)
            if (not tiles_dico[f"tile_{row_of_player_d - 1}_{col_of_player_l}_collision"]) and (not tiles_dico[f"tile_{row_of_player_d - 1}_{col_of_player_r}_collision"]):   
            # Regarde si le joueur touche la tile (ou les tiles s'il est au mileu) au dessus      
                player_pos[1] -= player_speed

        elif key_pressed[down] and player_pos[1] < height - img.get_height(): # Si la touche est pressé et si le joueur ne sors pas de l'écran (enlevable si la carte a des murs tout autour)
            # Regarde si le joueur touche la tile (ou les tiles s'il est au mileu) en dessous      
            if (not tiles_dico[f"tile_{row_of_player_u + 1}_{col_of_player_l}_collision"]) and (not tiles_dico[f"tile_{row_of_player_u + 1}_{col_of_player_r}_collision"]):   
                player_pos[1] += player_speed
                
        elif key_pressed[left] and player_pos[0] > 0: # Si la touche est pressé et si le joueur ne sors pas de l'écran (enlevable si la carte a des murs tout autour)
            # Regarde si le joueur touche la tile (ou les tiles s'il est au mileu) à gauche      
            if (not tiles_dico[f"tile_{row_of_player_u}_{col_of_player_r - 1}_collision"]) and (not tiles_dico[f"tile_{row_of_player_d}_{col_of_player_r  - 1}_collision"]):   
                player_pos[0] -= player_speed
                       
        elif key_pressed[right] and player_pos[0] < width - img.get_width(): # Si la touche est pressé et si le joueur ne sors pas de l'écran (enlevable si la carte a des murs tout autour)
            # Regarde si le joueur touche la tile (ou les tiles s'il est au mileu) à droite      
            if (not tiles_dico[f"tile_{row_of_player_u}_{col_of_player_l + 1}_collision"]) and (not tiles_dico[f"tile_{row_of_player_d}_{col_of_player_l + 1}_collision"]):   
                player_pos[0] += player_speed 
        screen.blit(img, (player_pos[0], player_pos[1]))


    
    tile_map = tile_map_1 # Pour pouvoir changer de niveau
        
    # Mini-map (or the actual game)
    for row in range(len(tile_map)):  
        for col in range(len(tile_map[row])):
            # Affiche la map
            x = col * tile_size * zoom_factor + 64
            y = row * tile_size * zoom_factor + 64
            screen.blit(tiles_list[tile_map[row][col]], (x, y))
            
            # Hitbox et bool pour la collision avec le joeur
            # Collision toujours fausse si la tile n'est pas un mur (tile 123 ici)
            tiles_dico[f"tile_{row}_{col}_rect"] = pygame.Rect(x, y, tiles_list[tile_map[row][col]].get_width(), tiles_list[tile_map[row][col]].get_height())
            tiles_dico[f"tile_{row}_{col}_collision"] = False
            if tile_map[row][col] == 123:
                tiles_dico[f"tile_{row}_{col}_collision"] = tiles_dico[f"tile_{row}_{col}_rect"].colliderect(player_rect)
            
    
    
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

    def coin(img, x, y):
        i = int(time/300 % 4) # Pas sur que ca marche ca doit etre dependent du combien de temps le reste du code prend....
        screen.blit(img[i], (x,y))
        coin_hitbox = pygame.Rect(x,y, img[i].get_width(), img[i].get_height())
        coin_collision = coin_hitbox.colliderect(player_rect)
        return coin_collision


          

    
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
    

    player(player_img)
    if not coin_collision_1:
        coin_collision_1 = coin(coin_frames, 500, 500)
    else:
        number_of_coins_collected += 1
        coin_collision_1 = True
    if not coin_collision_2:
        coin_collision_2 = coin(coin_frames,700, 500)
    else:
        number_of_coins_collected += 1
        coin_collision_2 = True
    if not coin_collision_3:
        coin_collision_3 = coin(coin_frames, 900, 500)
    else:
        number_of_coins_collected += 1
        coin_collision_3 = True



    pygame.display.flip()
    clock.tick(60)



pygame.quit()