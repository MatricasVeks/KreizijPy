import pygame
hp_image = pygame.image.load("assets/helt.png")
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
pygame.init()
font= pygame.font.SysFont("arialblack", 20)
class Entity():
    def __init__(self,image,pos,hp):
        self.image=image
        self.x=pos[0]
        self.y=pos[1]
        self.rect = self.image.get_rect(center=(self.x, self.y))
        self.flip=True
        self.jumping=False
        self.falling=True
        self.hp=hp
        self.plat=None


    def movex(self, plat, pos):
        if pos > 0 and self.flip:
            self.image = pygame.transform.flip(self.image, True, False)
            self.flip = False
        elif pos < 0 and not self.flip:
            self.image = pygame.transform.flip(self.image, True, False)
            self.flip = True

        self.x += pos
        self.rect = self.image.get_rect(center=(self.x, self.y))

        for p in plat:
            if self.rect.colliderect(p):

                if pos > 0:
                    self.rect.right = p.left

                elif pos < 0:
                    self.rect.left = p.right

                self.x = self.rect.centerx


    def movey(self, plat, pos):
        self.y += pos
        self.rect = self.image.get_rect(center=(self.x, self.y))

        for p in plat:
            if self.rect.colliderect(p):

                if pos > 0:
                    self.rect.bottom = p.top
                    self.y = self.rect.centery
                    self.falling = False
                    self.superfall=False
                    return p

                elif pos < 0:
                    self.rect.top = p.bottom
                    self.y = self.rect.centery
        return None

    def update(self, screen, camera):
        if camera is not None:
            camera_x = self.x - camera
        else:
            camera_x=self.x
        camera_y=self.y

        hp_text=font.render(f"Hp: {self.gethp()}", True, "White")
        hp_rec=hp_text.get_rect()
        hp_rec.center= (camera_x, camera_y-50)
        
        self.rect = self.image.get_rect(center=(camera_x, camera_y))
        screen.blit(self.image, self.rect)
        #screen.blit(hp_text,hp_rec)
    
    def draw_hp(self, screen, hp_image,camera):
        if camera is not None:
            camera_x = self.x - camera
        else:
            camera_x=self.x
        camera_y=self.y
        for i in range(self.gethp()):
            x = camera_x-10 + i * (hp_image.get_width() + 5)
            y = camera_y-55
            screen.blit(hp_image, (x, y))

    def sethp(self,hp):
        self.hp+=hp

    def gethp(self):
        return self.hp

    def getjump(self):
        return self.jumping
    
    def setjump(self,bo):
        self.jumping=bo
    
    def gety(self):
        return self.y
    
    def getx(self):
        return self.x
    
    def setx(self, x):
        self.x = x
    
    def sety(self, y):
        self.y = y

    def gethit(self,x):
        if x is not None and x.hitbox is not None:
            if self.rect.colliderect(x.hitbox):
                self.hp-=1
                return True
        return False

class Enemy(Entity):
    def __init__(self,image,pos,hp,cycles,direction):
        Entity.__init__(self,image,pos,hp)
        self.max_cycles=cycles
        self.direction=direction
        self.now = 0
        self.cycle = 0

        self.invinc=1
        self.got_hit=0

    def movex(self, plat, pos,dt):
        self.now  += dt
        if self.max_cycles!=0:
            if self.now  - self.cycle >= self.max_cycles:
                self.cycle = self.now 
                if self.direction:
                    self.direction=False
                else:
                    self.direction=True  
            if self.direction:
                Entity.movex(self,plat,pos)
            else:
                Entity.movex(self,plat,-pos)

    def movey(self, plat, pos,dt):
        Entity.movey(self,plat,pos)
    def getmaxcycles(self):
        return self.max_cycles
    def getcycles(self):
        return self.cycle
    def resetcycle(self):
        self.cycle=self.max_cycles

    def gethit(self,x):
        if not self.now - self.got_hit < self.invinc :
            if Entity.gethit(self,x):
                self.got_hit=self.now

class JEnemy(Entity):
    def __init__(self,image,pos,hp,cycles,direction,fly):
        Entity.__init__(self,image,pos,hp)
        self.direction=direction

        self.max_cycles=cycles
        self.now=0
        self.cycle = 0
        
        self.fly=fly
        if self.fly:
            self.falling=False
            self.jumpduration = 0.96
        else:
            self.jumpduration = 0.8

    def movex(self, plat, pos,dt):
        pass

    def movey(self, plat, pos,dt):
        self.now  += dt
        if self.now  - self.cycle >= self.max_cycles:
            self.jumping=True
            self.cycle = self.now 
        if self.jumping and not self.falling:  
            Entity.movey(self,plat,-pos)
            if self.now  - self.cycle >= self.jumpduration:
                self.jumping=False
                if not self.fly:
                    self.falling=True
                self.cycle = self.now 
        else:
            Entity.movey(self,plat,pos)

        

    def getmaxcycles(self):
        return self.max_cycles
    def getcycle(self):
        return self.cycle
    def resetcycle(self):
        self.cycle=self.max_cycles
    def setcycle(self,x):
        self.cycle=x

class Weapon(Entity):
    def __init__(self,image,atkimage,pos,hp,damage,name):
        #hp = durability?
        Entity.__init__(self,image,pos,hp)
        self.image=image.subsurface((0, 0, 30, 30))
        self.hp=None
        self.damage=damage
        self.name=name
        self.atkimage=atkimage
        self.atk_img=image.subsurface((30, 0, 30, 30))
        self.hitbox=None
