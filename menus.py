import pygame
from button import Button
from util import load_game, load_keybinds

#Function to stop button overflow
def wait_btn():
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONUP:
                waiting = False

def mainmenu(font,screen,sound,fulls):
    running=True
    level=0
    end=False
    start_btn = Button(image=None, pos=(640, 260), 
                            text="Start", font=font, color="White", hover_color="Green")
    load_btn = Button(image=None, pos=(640, 360), 
                                text="Load", font=font, color="White", hover_color="Green") 
    options_btn = Button(image=None, pos=(640, 460), 
                                text="Options", font=font, color="White", hover_color="Green")
    quit_btn = Button(image=None, pos=(640, 560), 
                                text="Quit", font=font, color="White", hover_color="Green")
    main_text=font.render("Kreizij Py", True, "White")
    main_rec=main_text.get_rect()
    main_rec.center= (640, 100)
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                end=True
        screen.fill("black")
        screen.blit(main_text, main_rec)

        if start_btn.draw(screen):
            running = False
            wait_btn()
        
        if load_btn.draw(screen):
            level=load_game()
            wait_btn()
            running = False

        if options_btn.draw(screen):
            sound,fulls,end=options(font, screen,sound,fulls)
            wait_btn()
            
        if quit_btn.draw(screen):
            running = False
            end=True
            wait_btn()
        pygame.display.flip()
        if end:
            running=False
    return end,level,sound,fulls
        

def options(font,screen,sound,fulls):

    wait_btn()
    running=True
    end=False
    full_btn = Button(image=None, pos=(290, 260), 
                            text="Fullscreen", font=font, color="White", hover_color="Green")
    sound_btn = Button(image=None, pos=(290, 360), 
                                text="Sound", font=font, color="White", hover_color="Green")
    back_btn = Button(image=None, pos=(640, 560), 
                                text="Back", font=font, color="White", hover_color="Green")
    main_text=font.render("Options", True, "White")
    main_rec=main_text.get_rect()
    main_rec.center= (640, 100)

    sound_text=font.render("On", True, "Green")
    sound_rec=sound_text.get_rect()
    sound_rec.center= (990, 360)

    fulls_text=font.render("On", True, "Green")
    fulls_rec=fulls_text.get_rect()
    fulls_rec.center= (990, 260)
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                end=True
        keys = pygame.key.get_pressed()
        keybinds=load_keybinds()
        if keys[keybinds['pause']]:
            running = False
        
        if sound==1:
            sound_text=font.render("100%", True, "Green")
        elif sound==0.75:
            sound_text=font.render("75%", True, "Green")
        elif sound==0.5:
            sound_text=font.render("50%", True, "Green")
        elif sound==0.25:
            sound_text=font.render("25%", True, "Green")
        else:
            sound_text=font.render("Off", True, "Red")
        
        if fulls:
            fulls_text=font.render("On", True, "Green")
        else:
            fulls_text=font.render("Off", True, "Red")
        screen.fill((0,0,0))
        screen.blit(main_text, main_rec)
        screen.blit(sound_text, sound_rec)
        screen.blit(fulls_text, fulls_rec)
        if full_btn.draw(screen):
            pygame.display.toggle_fullscreen()
            if fulls:
                fulls=False
            else:
                fulls=True
            wait_btn()
        if sound_btn.draw(screen):
            if sound==1:
                sound=0
            elif sound==0.75:
                sound=1
            elif sound==0.5:
                sound=0.75
            elif sound==0.25:
                sound=0.5
            else:
                sound=0.25
            wait_btn()
        if back_btn.draw(screen):
            running=False
        pygame.display.flip()
        if end:
            running=False
    return sound,fulls,end