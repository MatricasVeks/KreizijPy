import pygame
from entity import JEnemy, Enemy, Weapon
from player import Player
from button import Button
from menus import options, mainmenu, wait_btn
from util import save_game, load_keybinds

# pygame setup
pygame.init()

global sound, SCREEN_WIDTH, SCREEN_HEIGHT, end, level, fulls
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
level=0
end = False
sound=0.25
fulls = False

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Kreizy Py")
font= pygame.font.SysFont("arialblack", 40)

# Load assets
player_img=pygame.image.load("assets/player.png")

mon1_img=pygame.image.load("assets/enemym.png")
mon2_img=pygame.image.load("assets/enemyj.png")
mon3_img=pygame.image.load("assets/enemyf.png")
wep1_img=pygame.image.load("assets/wep1.png")

atk1_img=pygame.image.load("assets/attack.png")
door_img=pygame.image.load("assets/door.png")

equipsound=pygame.mixer.Sound('assets/pizza.wav')
jumpsound=pygame.mixer.Sound('assets/jump.wav')
deathsound=pygame.mixer.Sound('assets/death.wav')
atttacksound=pygame.mixer.Sound('assets/attack.mp3')
endsound=pygame.mixer.Sound('assets/yippie.wav')
playerhitsound=pygame.mixer.Sound('assets/phit.mp3')
playerfellsound=pygame.mixer.Sound('assets/pfell.mp3')

img= pygame.image.load("assets/options_rec.png")

hp_image = pygame.image.load("assets/helt.png")
hp_image1=pygame.image.load("assets/ehelt.png")
hp_image1 = pygame.transform.scale(hp_image1, (20, 20))

bg_image = pygame.image.load("assets/background.png")


resume_btn = Button(image=img, pos=(640, 260), 
                                text="Resume", font=font, color="White", hover_color="Green")
options_btn = Button(image=img, pos=(640, 360), 
                                text="Options", font=font, color="White", hover_color="Green")
quit_btn = Button(image=img, pos=(640, 460), 
                                text="Quit", font=font, color="White", hover_color="Green")
retry_btn =Button(image=img, pos=(640, 460), 
                                text="Retry", font=font, color="White", hover_color="Green")

pause_text=font.render("Paused", True, "White")
pause_rec=pause_text.get_rect()
pause_rec.center= (640, 100)

keybinds=load_keybinds()

# set volume for all sounds
def setvolume():
    for x in [equipsound, jumpsound,deathsound,atttacksound,endsound,
              playerhitsound,playerfellsound]:
        x.set_volume(sound)

def lvl1():
    global end
    while True:
        platforms=[]
        platforms.append(pygame.Rect(0, 617, 450, 200))
        platforms.append(pygame.Rect(817, 617, 500, 200))
        
        platforms.append(pygame.Rect(0,0, 15, 720))
        platforms.append(pygame.Rect(1265 ,0, 15, 720))

        platforms.append(pygame.Rect(540, 440, 200, 50))

        spawn=(200, 360)
        player=Player(image=player_img,pos=spawn,hp=3)

        door=door_img
        door_rect=door.get_rect(center=(1161, 587))
        weapons= []
        enemies=[]
        enemies.append(Enemy(image=mon1_img,pos=(1000, 500),hp=1,cycles=1,direction=True))
        weapons.append(Weapon(image=wep1_img,pos=(640, 260),hp=1,damage=1,name="Baton",atkimage=atk1_img))
        
        if gamecycle(platforms,weapons,enemies,spawn,player,door,door_rect,1280):
            break
        if end:
            break

def lvl2():
    global end
    while True:
        platforms=[]
        #start
        platforms.append(pygame.Rect(0, 617, 170, 200))
        #end
        platforms.append(pygame.Rect(1117, 617, 300, 200))
        #malas
        platforms.append(pygame.Rect(0,0, 15, 720))
        platforms.append(pygame.Rect(1265 ,0, 15, 720))

        #middle platforms
        platforms.append(pygame.Rect(340, 440, 100, 50))
        platforms.append(pygame.Rect(640, 440, 100, 50))
        platforms.append(pygame.Rect(940, 440, 100, 50))

        spawn=(130, 550)
        player=Player(image=player_img,pos=spawn,hp=3)

        door=door_img
        door_rect=door.get_rect(center=(1200, 587))
        weapons= []
        enemies=[]
        enemies.append(JEnemy(image=mon2_img,pos=(690, 100),hp=1,cycles=1,direction=True,fly=False))
        weapons.append(Weapon(image=wep1_img,pos=(410, 260),hp=1,damage=1,name="Baton",atkimage=atk1_img))
        if gamecycle(platforms,weapons,enemies,spawn,player,door,door_rect,1280):
            break
        if end:
            break

def lvl3():
    global end
    while True:
        platforms=[]
        #start
        platforms.append(pygame.Rect(0, 600, 400, 200))

        #middle platforms
        platforms.append(pygame.Rect(700, 600, 300, 50))
        platforms.append(pygame.Rect(1200, 520, 600, 200))
        platforms.append(pygame.Rect(1300, 300, 400, 50))
        platforms.append(pygame.Rect(2000, 520, 300, 200))
        platforms.append(pygame.Rect(2500, 350, 100, 50))
        platforms.append(pygame.Rect(2800, 350, 100, 50))
        platforms.append(pygame.Rect(3100, 350, 100, 50))

        #end
        platforms.append(pygame.Rect(3400, 350, 300, 700))

        spawn=(200, 500)
        player=Player(image=player_img,pos=spawn,hp=3)

        door=door_img
        door_rect=door.get_rect(center=(3550, 320))
        weapons= []
        enemies=[]
        enemies.append(JEnemy(image=mon3_img,pos=(1100, 270),hp=1,cycles=1,direction=True,fly=True))
        enemies.append(JEnemy(image=mon3_img,pos=(1900, 250),hp=1,cycles=1,direction=True,fly=True))
        enemies.append(JEnemy(image=mon2_img,pos=(2850, 360),hp=1,cycles=1,direction=True,fly=False))
        enemies.append(Enemy(image=mon1_img,pos=(1250, 450),hp=1,cycles=2.4,direction=True))
        weapons.append(Weapon(image=wep1_img,pos=(1500, 200),hp=1,damage=1,name="Baton",atkimage=atk1_img))
        if gamecycle(platforms,weapons,enemies,spawn,player,door,door_rect,3700):
            break
        if end:
            break


def gamecycle(platforms,weapons,enemies,spawn,player,door,door_rect,level_width):
    running = True
    global end,fulls,sound
    dt = 0
    clock = pygame.time.Clock()
    game_paused = False
    while running:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                end = True
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == keybinds['pause']:
                    if not game_paused:
                        game_paused = True
                    elif game_paused and player.gethp()>0:
                        game_paused = False

        if game_paused == True:
            
            if player.gethp()<=0:
                pygame.display.set_caption("Kreizy Py (Lost)")
                pause_text=font.render("You lost :(", True, "Red")
                screen.blit(pause_text, pause_rec)
                if retry_btn.draw(screen):
                    pygame.display.set_caption("Kreizy Py")
                    game_paused=False
                    #reset level
                    running=False
                    return False
                
            else:
                #game_menu()
                pygame.display.set_caption("Paused")
                screen.fill("black")
                
                if resume_btn.draw(screen):
                    game_paused=False
                    wait_btn()
                    pygame.display.set_caption("Kreizy Py")
                if quit_btn.draw(screen):
                    end=True
                    running=False
                    wait_btn()
                if options_btn.draw(screen):
                    sound,fulls,end=options(font,screen,sound,fulls)
                    if end:
                        running=False
                    # sound volumes
                    setvolume()
                    #wait_btn()

            pygame.display.flip()

                
        else:
            screen.fill("black")

            camera = player.rect.centerx - SCREEN_WIDTH // 2
            camera = max(0, min(camera, level_width - SCREEN_WIDTH))
            
            for p in platforms:
                pygame.draw.rect(screen, (200, 200, 200),
                    pygame.Rect(p.x - camera, p.y, p.width, p.height))

            keys = pygame.key.get_pressed()
            if keys[keybinds['up']]:
                if not enemies and player.getrect().colliderect(door_rect):
                    return True
                elif not player.getjump() and not player.getfall():
                    player.setjump(True)
                    jumpsound.stop()
                    jumpsound.play()
                    player.resetcycle()
            if keys[keybinds['down']]:
                if player.getjump():
                    player.setjump(False)
                    player.setfall(True)
                    player.setsfall(True)
                    player.resetcycle()
                elif not player.getsfall():
                    player.movey(plat=platforms, pos = 300 * dt)
            if keys[keybinds['left']]:
                player.movex(plat=platforms,pos = -300 * dt)
            if keys[keybinds['right']]:
                player.movex(plat=platforms,pos =300 * dt)
            if keys[keybinds['attack']]:
                if player.useweapon():
                    pass
            if not enemies:
                screen.blit(door,door_rect.move(-camera,0))
                player.hit=False

            for x in enemies:
                x.movex(plat=platforms,pos=200*dt,dt=dt)
                x.movey(plat=platforms, pos = 300 * dt,dt=dt)
                if x.gety()>SCREEN_HEIGHT:
                    x.sethp(0)
                if x.gethit(player.getweapon()):
                    atttacksound.play()
                if x.gethp()<=0:
                    enemies.remove(x)
                if player.gethit(x):
                    playerhitsound.play()
                    pass
                x.draw_hp(screen, hp_image1,camera)
                x.update(screen,camera)
                
            
            player.update(screen,camera,dt)
            
            for x in weapons:
                if x.rect.colliderect(player.getrect()):
                    player.equipweapon(x)
                    if sound:
                        equipsound.play()
                    weapons.remove(x)
                x.update(screen, camera)

            if player.gety()>SCREEN_HEIGHT:
                player.setx(spawn[0])
                player.sety(spawn[1])
                playerfellsound.play()
                player.fell()

            if player.gethp()<=0:
                deathsound.play()
                game_paused=True

            if player.getjump():
                player.movey(plat=platforms, pos = -300 * dt)
                player.setcycle(1)
                if player.getcycle()>50:
                    player.resetcycle()
                    player.setjump(False)
                    player.setfall(True)
            elif player.getsfall():
                player.movey(plat=platforms, pos = 700 * dt)
            else:
                player.movey(plat=platforms, pos = 300 * dt)

            player.draw_hp(screen, hp_image)

            
            
        # flip() the display to put your work on screen
        pygame.display.flip()

            # limits FPS to 60
            # dt is delta time in seconds since last frame, used for framerate-
            # independent physics.
        dt = clock.tick(60) / 1000

def invalid_save():

    resume_btn = Button(image=None, pos=(640, 560), 
                                text="Back", font=font, color="White", hover_color="Green")
    running=True
    pause_rec.center= (400, SCREEN_HEIGHT//2)
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return True
        keys = pygame.key.get_pressed()
        if keys[keybinds['pause']]:
            running = False
        screen.fill("black")
        pause_text=font.render("Invalid save! Explode save and start new game!", True, "White")
        screen.blit(pause_text, pause_rec)
        if resume_btn.draw(screen):
                running = False
                wait_btn()
                return False
        pygame.display.flip()
    return False

#level
levels=[]
levels.append(lvl1)
levels.append(lvl2)
levels.append(lvl3)

level=100
running=True
while running:
    end,level,sound,fulls=mainmenu(font,screen,sound,fulls)
    if level>=len(levels):
        end=invalid_save()
        if end:
            running=False
    else:
        running=False
    
setvolume()

try:
    while not end:
        levels[level]()
        save_game(level)
        level += 1
except:
    print()
    running=True
    if level==len(levels):
        endsound.play()
        while running:
            for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
            screen.fill("black")
            pause_text=font.render("You win!", True, "White")
            screen.blit(pause_text, pause_rec)
            if quit_btn.draw(screen):
                    running = False
                    wait_btn()
            pygame.display.flip()

pygame.quit()