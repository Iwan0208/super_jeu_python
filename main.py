from enum import Enum
import pygame
from random import randint

TAILLE_TUILE = 40
"Taille en pixel de la tuile"

TAILLE_FENETRE = {
    'x': 1280 // TAILLE_TUILE,
    'y': 720 // TAILLE_TUILE
}
"""Taille en nombre de tuiles de la fenetre\n
(la fenetre fait 1280x720 pixels)"""


class Direction(Enum):
    "Directions possibles pour les mouvements du serpent"
    GAUCHE = 0
    HAUT = 1
    DROITE = 2
    BAS = 3

    # quand on fait par ex Direction.BAS - Direction.HAUT
    def __sub__(self, other):
        return abs(self.value - other.value)

class Element:
    """Tous les éléments qui seront affichés à l'écran\n
    Éventuellement des éléments avec quoi le joueur peut intéragir avec"""

    listeElements = []
    "Liste des tous les éléments créés (utilisé pour l'affichage)"

    def __init__(self, x: int, y: int, couleur: tuple[int, int, int]):
        self.x: int = x
        self.y: int = y
        self.couleur = couleur

        self.listeElements.append(self)

    def affiche(self, screen: pygame.surface.Surface):
        """Affiche l'élément à l'écran"""
        pygame.draw.rect(screen, self.couleur, 
                         pygame.rect.Rect(TAILLE_TUILE * self.x + 1, TAILLE_TUILE * self.y + 1, TAILLE_TUILE - 2, TAILLE_TUILE - 2)
                )

    def collision(self, other) -> bool:
        """Teste la collision entre 2 éléments"""
        return self.x == other.x and self.y == other.y

    def dans_ecran(self) -> bool:
        """Teste si l'élément n'est pas en dehors des limites de l'écran"""
        return self.x >= 0 and self.y >= 0 and self.x < TAILLE_FENETRE['x'] and self.y < TAILLE_FENETRE['y']


class Serpent(Element):
    def __init__(self, x: int, y: int, cooldown_deplac: int = 20):
        super().__init__(x, y, pygame.Color(0, 255, 0))
        self.queue: list[Element] = []
        "Queue du serpent, avec tous les éléments individuels dans une liste"

        self.cooldown_deplac: int = cooldown_deplac
        "Le temps (en frames) avant le prochain déplacement du serpent"
        self.cooldown_deplac_max: int = cooldown_deplac
        "Le temps (en frames) entre 2 déplacements"

        self.turned_since_last_move = False
        "Permet d'éviter de faire un demi-tour sur soi"

        self.direction: int = Direction.BAS
        "Direction vers laquelle le serpent ira la prochaine fois"

    def deplace(self):
        """Déplace le joueur (le serpent) selon la direction qu'il regarde"""

        if self.cooldown_deplac > 0:
            # S'il est toujours en cooldown, on le décrémente et on ne le déplace pas
            self.cooldown_deplac -= 1
            return

        self.turned_since_last_move = False

        # on déplace toute sa queue
        for i in range(len(self.queue)-1, 0, -1):
            self.queue[i].x = self.queue[i-1].x
            self.queue[i].y = self.queue[i-1].y

        # on déplace le dernier (ou premier) élément de sa queue
        if len(self.queue) > 0:
            self.queue[0].x = self.x
            self.queue[0].y = self.y

        # on regarde quelle direction il regarde, et déplace la tête
        match self.direction:
            case Direction.GAUCHE:
                self.x -= 1
            case Direction.HAUT:
                self.y -= 1
            case Direction.DROITE:
                self.x += 1
            case Direction.BAS:
                self.y += 1

        # on remet le cooldown de déplacement à 0
        self.cooldown_deplac = self.cooldown_deplac_max

    def affiche(self, screen: pygame.surface.Surface):
        "Affiche le serpent à l'écran (la tête + la queue)"
        super().affiche(screen)

        # Permet de différencier la tête du reste du corps
        TAILLE_LANGUE = 10

        langue = pygame.Rect(TAILLE_TUILE * (self.x + 0.5) - TAILLE_LANGUE/2, TAILLE_TUILE * (self.y + 0.5) - TAILLE_LANGUE/2, TAILLE_LANGUE, TAILLE_LANGUE)

        # on décale sa langue selon où il regarde
        match (self.direction):
            case Direction.DROITE:
                langue.x = TAILLE_TUILE * (self.x + 1) - TAILLE_LANGUE - 1
            case Direction.GAUCHE:
                langue.x = TAILLE_TUILE * (self.x) + 1
            case Direction.HAUT:
                langue.y = TAILLE_TUILE * (self.y) + 1
            case Direction.BAS:
                langue.y = TAILLE_TUILE * (self.y + 1) - TAILLE_LANGUE - 1

        pygame.draw.rect(screen, pygame.Color(255, 0, 0), langue)

        # affiche la queue
        for bloc in self.queue:
            bloc.affiche(screen)

    def set_direction(self, direction: Direction):
        "Change la direction que regarde le serpent"

        if self.turned_since_last_move:
            # s'il a déjà tourné depuis son dernier mouvement, alors on change pas la direction
            return

        # s'il essaie d'aller dans la direction opposée qu'actuelle, on l'en empêche
        if direction - self.direction == 2:
            return

        self.direction = direction
        self.turned_since_last_move = True

    def ajoute(self):
        "Ajoute un morceau de queue au bout de la queue"
        self.queue.append(Element(-1, -1, pygame.Color(0, 255, 0)))

    def collision_queue(self):
        "Teste si la tête du serpent colisionne avec sa queue"
        for bloc in self.queue:
            if self.collision(bloc):
                return True
        return False


def main():
    # Démarre Pygame
    pygame.init()
    pygame.font.init()

    font = pygame.font.Font(None, 50)
    deadlabel = font.render("You died", True, (255, 0, 0))

    # Fenetre où vont s'afficher tous les éléments
    screen = pygame.display.set_mode((TAILLE_FENETRE['x'] * TAILLE_TUILE, TAILLE_FENETRE['y'] * TAILLE_TUILE))

    # Pour gérer le temps des frames et tout
    clock = pygame.time.Clock()
    
    running = True

    serpent = Serpent(2, 2)
    pomme = Element(randint(0, TAILLE_FENETRE['x']-1), randint(0, TAILLE_FENETRE['y']-1), pygame.Color(255, 0, 0))

    while running:
        # Evenements divers et variés (ex : appuyer sur le X de la fenetre)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Evenements liés au clavier
        keys_pressed = pygame.key.get_pressed()

        # test si la touche flèche droite est pressée (etc.)
        if keys_pressed[pygame.K_RIGHT]:
            serpent.set_direction(Direction.DROITE)
        if keys_pressed[pygame.K_LEFT]:
            serpent.set_direction(Direction.GAUCHE)
        if keys_pressed[pygame.K_DOWN]:
            serpent.set_direction(Direction.BAS)
        if keys_pressed[pygame.K_UP]:
            serpent.set_direction(Direction.HAUT)

        # remplis l'écran de noir (pour effacer ce qu'il y avait avant)
        screen.fill("black")

        pomme.affiche(screen)

        if serpent.collision(pomme):
            serpent.ajoute()
            pomme = Element(randint(0, TAILLE_FENETRE['x']-1), randint(0, TAILLE_FENETRE['y']-1), pygame.Color(255, 0, 0))

        if serpent.collision_queue() or not serpent.dans_ecran():
            screen.blit(deadlabel, (screen.get_width() // 2 - deadlabel.get_width() // 2,
            screen.get_height() // 2 - deadlabel.get_height() // 2))
            pygame.display.flip()
            pygame.time.wait(1000)
            running = False

        serpent.deplace()
        serpent.affiche(screen)

        # met à jour l'affichage de la fenetre et les éléments dedans
        pygame.display.flip()

        clock.tick(60)  # permet de limiter à 60 FPS

    # ferme la fenetre
    pygame.quit()




if __name__ == '__main__':
    main()