class Wall:
    def __init__(self, pos, image):
        self.image = image
        self.rect = image.get_rect(topleft=pos)

    def draw(self, surf):
        surf.blit(self.image, self.rect)
