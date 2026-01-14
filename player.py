import pygame
from entity import Entity

class Player(Entity):

    def __init__(self,image,pos,hp):
        Entity.__init__(self,image,pos,hp)
        self.superfall=False
        self.hp=hp
        self.invinc=1

        self.now=0
        self.got_hit=0
        
        self.plat=None
        self.image = image.subsurface((0, 0, 60, 60))
        self.run_image = image.subsurface((60, 0, 60, 60))
        self.run=False
        self.hit=False

        self.weapon = None
        self.weapon_cooldown = 1
        self.last_weapon_use = 0
        self.image_start_time = 0
        self.image_duration = 0.4
        self.show_image=False
    
    def useweapon(self):

        # pārbauda cooldown
        if self.now - self.last_weapon_use < self.weapon_cooldown:
            return False

        if self.weapon is not None:
            if self.weapon.name == "Baton":
                self.last_weapon_use = self.now
                self.image_start_time = self.now
                self.show_image=True
                return True

        return False

    def gethit(self,x):
        if not self.now - self.got_hit < self.invinc :
            if self.rect.colliderect(x):
                self.hp-=1
                self.got_hit=self.now
                self.hit=True
                return True
            else:
                self.hit=False
                return False
        return False
    
    def fell(self):
        self.hp-=1
        self.got_hit=self.now
        self.hit=True

    def movey(self, plat, pos):
        p=Entity.movey(self, plat, pos)
        if p is not None:
            self.plat=p
        
    def getsfall(self):
        return self.superfall
    
    def setsfall(self,x):
        self.superfall=x

    def movex(self, plat, pos):
        #flip prieks weapon un animation
        if self.weapon is not None:
            if pos > 0 and self.flip:
                self.weapon.image = pygame.transform.flip(self.weapon.image, True, False)
                #self.weapon.atk_img = pygame.transform.flip(self.weapon.atk_img, True, False)
            elif pos < 0 and not self.flip:
                self.weapon.image = pygame.transform.flip(self.weapon.image, True, False)
                #self.weapon.atk_img = pygame.transform.flip(self.weapon.atk_img, True, False)
       
        #Pireks run, bet jabut labakam veidam :P
        if pos > 0 and self.flip:
            self.run_image=pygame.transform.flip(self.run_image, True, False)
        elif pos < 0 and not self.flip:
            self.run_image=pygame.transform.flip(self.run_image, True, False)
        super().movex(plat, pos)
        self.run=True

    
    def update(self, screen,camera,dt):
        self.now += dt
        camera_x = self.x - camera
        camera_y=self.y

        if self.hit:
            a=pygame.Rect(camera_x-40, camera_y-40, 80, 80)
            pygame.draw.rect(screen,"red",a)
        

        if not self.run:
            self.rect = self.image.get_rect(center=(camera_x, camera_y))
            screen.blit(self.image, self.rect)
        else:
            self.rect = self.run_image.get_rect(center=(camera_x, camera_y))
            screen.blit(self.run_image, self.rect)
            self.run=False
        


        #if weapon equipped
        if self.weapon is not None:
            if self.flip:
                self.weapon.x=camera_x-20
            else:
                self.weapon.x=camera_x+20
            self.weapon.y=camera_y
            self.weapon.rect = self.weapon.image.get_rect(center=(self.weapon.x, self.weapon.y))
            if self.show_image:
                screen.blit(self.weapon.atk_img, self.weapon.rect)
            else:
                screen.blit(self.weapon.image, self.weapon.rect)
        
            # attack animation
            if self.show_image:
                
                if self.flip: #pa kreisi
                    image=pygame.transform.flip(self.weapon.atkimage, True, False)
                    image_rect=image.get_rect()
                    image_rect.center=(camera_x-60, self.rect.centery)
                    self.weapon.hitbox=image.get_rect(center=(self.x-60, self.y))
                else:
                    image=self.weapon.atkimage
                    image_rect=image.get_rect()
                    image_rect.center=(camera_x+60, self.rect.centery)
                    self.weapon.hitbox=image.get_rect(center=(self.x+60, self.y))

                screen.blit(image,image_rect)

                if self.now - self.image_start_time > self.image_duration:
                    self.weapon.hitbox=None
                    self.show_image = False

    def draw_hp(self, screen, hp_image):
        for i in range(self.gethp()):
            x = 30 + i * (hp_image.get_width() + 5)
            y = 10
            screen.blit(hp_image, (x, y))

    def equipweapon(self, weapon):
        self.weapon = weapon

    def getweapon(self):
        return self.weapon

    def reset(self,spawn):
        self.hp=3
        self.jumping=False
        self.falling=True
        self.superfall=False
        self.weapon=None
        self.x=spawn[0]
        self.y=spawn[1]
    
    def setx(self, x):
        if self.plat is not None:
            self.x = self.plat.centerx
        else:
            self.x =x
    
    def sety(self, y):
        if self.plat is not None:
            self.y = self.plat.centery-150
        else:
             self.y =y
    
    def sethp(self,hp):
        self.hp+=hp

    def gethp(self):
        return self.hp

    def getjump(self):
        return self.jumping
    
    def setjump(self,bo):
        self.jumping=bo

    def getfall(self):
        return self.falling
    
    def setfall(self,bo):
        self.falling=bo
    
    def getcycle(self):
        return self.cycle
        
    def setcycle(self,x):
        self.cycle+=x

    def resetcycle(self):
        self.cycle=0

    def getrect(self):
        return self.rect
    