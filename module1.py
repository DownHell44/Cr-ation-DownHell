
# Créé par Noah.Moulet, le 01/12/2026 en Python 3

import pygame

pygame.init()

screen = pygame.display.set_mode((1250, 720))
pygame.display.set_caption("DownHell")

clock = pygame.time.Clock()
running = True

# Joueur
image = pygame.image.load("skate.png").convert_alpha()

# Suppression du fond blanc
for x in range(image.get_width()):
    for y in range(image.get_height()):
        r, g, b, a = image.get_at((x, y))

        if r > 245 and g > 245 and b > 245:
            image.set_at((x, y), (255, 255, 255, 0))

image = pygame.transform.scale(image, (250, 250))

player_pos = pygame.Vector2(
    screen.get_width() / 2,
    screen.get_height() / 1.25
)

# Route
route = pygame.image.load("route.png").convert()
route = pygame.transform.scale(route, (900, 720))

# Blocs de route
route_y = 0
vitesse_route = 300

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Déplacement du joueur
    keys = pygame.key.get_pressed()

    if keys[pygame.K_z]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_q]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

    # Limites de l'écran
    if player_pos.x < 0:
        player_pos.x = 0

    if player_pos.x > 1250 - image.get_width():
        player_pos.x = 1250 - image.get_width()

    if player_pos.y < 0:
        player_pos.y = 0

    if player_pos.y > 720 - image.get_height():
        player_pos.y = 720 - image.get_height()

    # Déplacement de la route
    route_y += vitesse_route * dt

    if route_y >= 720:
        route_y -= 720

    # Affichage
    screen.fill((40, 130, 40))

    # Bloc 1
    screen.blit(route, (175, route_y))

    # Bloc 2
    screen.blit(route, (175, route_y - 720))

    # Joueur
    screen.blit(image, player_pos)

    pygame.display.flip()

pygame.quit()
