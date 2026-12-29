import pygame 
pygame.init()

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((640,480))
        pygame.display.set_caption('NINJA GAME')


    def rn(self):
        run = True
        self.clock=pygame.time.Clock()
        while run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    run=False

            pygame.display.update()
            self.clock.tick(60)
Game().rn()            