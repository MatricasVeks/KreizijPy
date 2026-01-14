import pygame

class Button():
    def __init__(self,image,pos,text,color,hover_color,font):
        self.image=image
        self.color=color
        self.hover_color=hover_color
        self.x=pos[0]
        self.y=pos[1]
        self.font=font

        self.text_input=text
        self.text = self.font.render(self.text_input, True, self.color)

        if self.image is None:
            self.image = self.text
        self.rect = self.image.get_rect(center=(self.x, self.y))
        self.text_rect = self.text.get_rect(center=(self.x, self.y))
        self.clicked = False

        

    def draw(self, screen):
        action = False
        pos = pygame.mouse.get_pos()
        
        if self.rect.collidepoint(pos):
            self.changeColor(True)
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                        self.clicked = True
                        action = True
            if pygame.mouse.get_pressed()[0] == 0:
                        self.clicked = False
        else:
            self.changeColor(False)

        if self.image is not None:
            screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)
        return action
    
    def setclicked(self,x):
         self.clicked=x
    
    def changeColor(self, bol):  
        if bol:
            self.text=self.font.render(self.text_input, True, self.hover_color)
        else:
            self.text=self.font.render(self.text_input, True, self.color)

    