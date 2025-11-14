import pgzrun
import random

print("ciao questa è la console")
WIDTH = 500
HEIGHT = 500

TITLE = "Jappy"
FPS = 60

logo = Actor("logos",(250,150))

def logos():
    animate(logo, angle=25, duration=2, on_finished=logos1)

def logos1():
    animate(logo, angle=-35, duration=2, on_finished=logos)

logos()

j = Actor("jappy",(50, 438))
t = Actor("terra",(250, 485))
cielo = Actor("cielo")
crediti = Actor("crediti",(250,740)) 
play = Actor("play",(250,300))
credit = Actor("crediti!",(250,400))  
close = Actor("close",(25,25))
cartello = Actor("cartello!",(200,438))
pistola = Actor("pistola",(300,438))
spiegacarte = Actor("spiegacarte",(250,250))
j1 = Actor("j1",(250,250))
fuoco = Actor("fuoco",(520,438))
gamend = Actor("game-over")
terraad = Actor("terraad",(130,325))
te = Actor("terraa",(310,325))
p = Actor("portale",(250,150))
p1 = Actor("portale",(200,438))
td = Actor("td",(250,485))
sr = Actor("sr")
sg = Actor("sg",(250,400))
pulsante = Actor("pulsante",(452,438))
pulsante_full = Actor("pulsante_full")
death_played = False 
l = 438
fuocod = Actor("fuoco",(1000,1000))
fuocos = Actor("fuoco",(1000,1000))
#boss
boss = Actor("boss!",(400,370))  # Cambiato in minuscolo
# nemici
cr  = Actor("cr",(400,438))   # basso a destra
cr1 = Actor("cr",(360,150))   # in alto a sinistra
cr2 = Actor("cr",(150,300))   # al centro sinistra
cr3 = Actor("cr",(500,250))   # a destra a metà altezza

# stato nemici
frame_p = 1
crs  = "no"
crs1 = "no"
crs2 = "no"
crs3 = "no"
ps = "no"
vinto = "no"
fuocol = 438
bosss = "of"
bossvita = 10
sboss = 0
livello_uno = "no"
letto = "no"
g = 0
mode = "menu"
jump_status = "of"
pistola_presa = "no"
boss_music_playing = False
music.play("game")
scrs = 1

def scr():
    global scrs, cr, cr1
    if mode == "lv4":
        if scrs == 1:
            cr.pos = (180, 220)
            cr1.pos = (350, 440)
            scrs = 2
        elif scrs == 2:
            cr.pos = (180, 440)
            cr1.pos = (350, 220)
            scrs = 1
        clock.schedule(scr, 1)
def p_a():
    global pulsante,frame_p
    if mode == "lv4" and pulsante_full.image == "pulsante_full" and frame_p == 1:
        pulsante.image = "pulsante"
        frame_p = 2
    elif mode == "lv4" and pulsante_full.image == "pulsante_full" and frame_p == 2:
        pulsante.image = "pulsante_2"
        frame_p = 1
    clock.schedule(p_a, 0.5)
        
    
        
    
    
    

def reset_jump():
    global jump_status
    jump_status = "of"

def jump():
    print("saltando...")
    global jump_status
    if jump_status == "on":
        return
    jump_status = "on"
    animate(j, pos=(j.x, j.y - 120), duration=0.35, tween='decelerate', on_finished=fall)

def fall():
    print("cadendo...")
    animate(j, pos=(j.x, l), duration=0.40, tween='accelerate', on_finished=reset_jump)
def sbosss():
    global pistola_presa, letto, crediti, fuocol, l,bosss,sboss,fuocos,fuocod
    sboss = random.randint(1,4)
    if sboss == 1:
        boss.pos = (500,104)
        fuocos.pos = (500,438)
    elif sboss == 2:
        boss.pos = (385,122)
        fuocos.pos = (500,438)
    elif sboss == 3:
        boss.pos = (248,126)
        fuocos.pos = (500,438)
        fuocod.pos = (0,438)
        sboss = random.randint(1,2)
    elif sboss == 4:
        fuocod.pos = (0,438)

def draw():
    global mode, g, letto , fuoco , fuocol , l , crs , crs1 ,crs2,crs3,pistola_presa,bossvita,sboss,bosss,fuocos,vinto,j,boss,cielo,mode,boss_music_playing,scrs,pulsante_full,death_played
    if mode == "menu":
        boss_music_playing = False
        cielo.angle = 0
        pistola_presa = "no"
        letto = "no"
        j.x = 50
        g = 0
        cielo.draw()
        play.draw()
        credit.draw()
        logo.draw()
        j.pos = (50, 438)
        fuocos.pos = (1000,1000)
        fuocod.pos = (1000,1000)

    if mode == "game":
        fuoco.draw()
        l = 438
        bosss = "of"
        fuocol = 438
        cielo.draw()
        t.draw()
        cartello.draw()
        j.draw()
        pistola.draw()
        bossvita = 1000
        pistola.pos = (300,438)
        if crs  == "no": 
            cr.angle = 0
            cr.draw()
            cr.pos = (400,438)
        if crs1 == "no":
            cr1.angle = 0
            cr1.draw()
            cr1.pos = (360,150)
        if crs2 == "no":
            cr2.angle = 0
            cr2.draw()
            cr2.pos = (150,300)
        if crs3 == "no":
            cr3.angle = 0
            cr3.draw()
            cr3.pos = (500,250)
        if letto == "si":
            fuoco.draw()
        if cartello.colliderect(j) and keyboard.E:
            spiegacarte.draw()
        if (cr.colliderect(j) and crs=="no") or (cr1.colliderect(j) and crs1=="no") or (cr2.colliderect(j) and crs2=="no") or (cr3.colliderect(j) and crs3=="no") or fuoco.colliderect(j):
            g = 1
        if g == 1:
            if not death_played:
                sounds.morte.play()
                death_played = True
            fuocol = 10000000000000
            cielo.draw()
            gamend.draw()
            j1.draw()
            sg.draw()
            crs  = "no"
            crs1 = "no"
            crs2 = "no"
            crs3 = "no"
            letto = "no"
            pistola_presa = "no"
            if keyboard.P:
                g=0
                j.pos = (50, 438)
                pistola.pos = (300,438)
                mode = "menu"
                death_played = False
        if j.x >= 500 and crs=="si" and crs1=="si" and crs2=="si" and crs3=="si" and g==0:
            fuoco.y = 150
            fuoco.x = 200
            mode = "lv2"
            j.x = 20
            cr.pos = (150,50)
            cr1.pos = (350,50)
            cr2.pos = (100,350)
            cr3.pos = (400,400)
            crs = "no"
            crs1 = "no"
            crs2 = "no"
            crs3 = "no"
            p.pos = (250,150)
            
            # Reset posizione per livello 2
            j.pos = (20, 438)
            l = 438

    if mode == "lv2":
        fuoco.y = 150
        if j.colliderect(fuoco):
            g = 1
        cielo.draw()
        te.draw()        
        p.draw()
        p1.draw()
        fuoco.draw()
        t.draw()
        if crs  == "no":
            cr.draw()
        if crs1 == "no":
            cr1.draw()
        if crs2 == "no":
            cr2.draw()
        if crs3 == "no":
            cr3.draw()
        j.draw()
        pistola.draw()
        if j.x >= 190 and l == 150:
            j.x = 191
        if j.x <= 300 and l == 150:
            j.x = 299
        if j.x >= 500 and crs=="si" and crs1=="si" and crs2=="si" and crs3=="si" and g==0:
            mode = "bonus"
            j.x = 50
            pistola.x = 100
            crs = "no"
            crs1 = "no"
            crs2 = "no"
            crs3 = "no"
            fuoco.pos = (1000,1000)
        if (cr.colliderect(j) and crs=="no") or (cr1.colliderect(j) and crs1=="no") or (cr2.colliderect(j) and crs2=="no") or (cr3.colliderect(j) and crs3=="no") or fuoco.colliderect(j):
            g = 1
        if g == 1:
            if not death_played:
                sounds.morte.play()
                death_played = True
            fuocol = 10000000000000
            cielo.draw()
            gamend.draw()
            j1.draw()
            sg.draw()
            crs  = "no"
            crs1 = "no"
            crs2 = "no"
            crs3 = "no"
            letto = "no"
            pistola_presa = "no"
            scrs = 3
            if keyboard.P:
                g=0
                j.pos = (50, 438)
                pistola.pos = (300,438)
                mode = "menu"
                death_played = False
    if mode == "bonus":
        fuocol = 1000000000
        fuoco.pos = (1000,1000)
        cielo.draw()
        j.draw()
        pistola.draw()
        fuoco.draw()
        cr.draw()
        cr1.draw()
        cr2.draw()
        cr3.draw()
        if crs  == "no": 
            cr.draw()
            cr.pos = (400,438)
        if crs1 == "no": 
            cr1.draw()
            cr1.pos = (360,150)
        if crs2 == "no": 
            cr2.draw()
            cr2.pos = (150,300)
        if crs3 == "no": 
            cr3.draw()
            cr3.pos = (500,250)
        if (cr.colliderect(j) and crs=="no") or (cr1.colliderect(j) and crs1=="no") or (cr2.colliderect(j) and crs2=="no") or (cr3.colliderect(j) and crs3=="no") or fuoco.colliderect(j):
            g = 1
        if g == 1:
            if not death_played:
                sounds.morte.play()
                death_played = True
            fuocol = 10000000000000
            cielo.draw()
            gamend.draw()
            j1.draw()
            sg.draw()
            j.angle = 0
            pistola.angle = 0
            cr.angle = 0
            cr1.angle = 0
            cr2.angle = 0
            cr3.angle = 0
            crs  = "no"
            crs1 = "no"
            crs2 = "no"
            crs3 = "no"
            letto = "no"
            pistola_presa = "no"
            if keyboard.P:
                g=0
                j.pos = (50, 438)
                pistola.pos = (300,438)
                mode = "menu"
                death_played = False
        if j.x >= 500 and crs=="si" and crs1=="si" and crs2=="si" and crs3=="si" and g==0:
            #mode = "lv4"
            #j.x = 50
            #pistola.x = 100
            #fuocol = 438
            #bossvita = 10
            #bosss = "on"
            #fuoco.x = 500
            #fuoco.y = 438
            #fuocod.pos = (1000,1000)
            #fuocos.pos = (1000,1000)
            #j.angle = 0
            #pistola.angle = 0
            mode = "lv4"
            j.x = 50
            pistola.x = 100
            fuocol = 1000
            bossvita = 10
            bosss = "of"
            fuoco.x = 1000
            fuoco.y = 1000
            fuocod.pos = (1000,1000)
            fuocos.pos = (1000,1000)
            j.angle = 0
            pistola.angle = 0
            crs = "no"
            crs1 = "no"
            crs2 = "no"
            crs3 = "no"
            cr.pos = (247,440)
            cr1.pos = (400,440)
            cr2.pos = (317,84)
            cr3.pos = (454,106)
            cr.image = "crsc"
            cr1.image = "crsc"
            cr2.image = "crsc"
            cr3.image = "crsc"
            p1.pos = (50,438)
            p.pos = (50,150)
            p_a()
            scrs = 1
            scr()
    if mode == "lv4":
        sr.draw()
        terraad.draw()
        p.draw()
        p1.draw()
        pulsante.draw()
        j.draw()
        td.draw()
        pistola.draw()
        if pulsante_full.image == "pulsante_full_2":
            pulsante.image = "pulsante_3"
        if crs  == "no": 
            cr.angle = 0
            cr.draw()
        if crs1 == "no":
            cr1.angle = 0
            cr1.draw()
        if j.y == 150:
            if crs2  == "no": 
                cr2.angle = 0
                cr2.pos = (317,84)
                cr2.draw()
            if crs3 == "no":
                cr3.angle = 0
                cr3.pos = (454,106)
                cr3.draw()
        else:
            if crs2  == "no": 
                cr2.pos = (1000,1000)
            if crs3 == "no":
                cr3.pos = (1000,1000)
        if pulsante.colliderect(j) and keyboard.E:
            pulsante_full.pos = (250,250)
        else:
            pulsante_full.pos = (1000,1000)
        fuoco.draw()
        pulsante_full.draw()
        if (cr.colliderect(j) and crs=="no") or (cr1.colliderect(j) and crs1=="no") or (cr2.colliderect(j) and crs2=="no") or (cr3.colliderect(j) and crs3=="no") or fuoco.colliderect(j):
            g = 1
        
        if g == 1:
            if not death_played:
                sounds.morte.play()
                death_played = True
            fuocol = 10000000000000
            cielo.draw()
            gamend.draw()
            j1.draw()
            sg.draw()
            crs  = "no"
            crs1 = "no"
            crs2 = "no"
            crs3 = "no"
            letto = "no"
            pistola_presa = "no"
            cr.image = "cr"
            cr1.image = "cr"
            cr2.image = "cr"
            cr3.image = "cr"
            scrs = 3
            pulsante_full.image = "pulsante_full"
            
            if keyboard.P:
                g=0
                j.pos = (50, 438)
                pistola.pos = (300,438)
                mode = "menu"
                death_played = False
        if j.x >= 500 and crs=="si" and crs1=="si" and crs2=="si" and crs3=="si" and g==0:
            mode = "lv3"
            j.x = 50
            pistola.x = 100
            fuocol = 438
            bossvita = 10
            bosss = "on"
            fuoco.x = 500
            fuoco.y = 438
            fuocod.pos = (1000,1000)
            fuocos.pos = (1000,1000)
            j.angle = 0
            pistola.angle = 0
            
    if mode == "lv3":
        bosss = "on"
        sr.draw()
        td.draw()
        j.draw()
        boss.draw()
        pistola.draw()
        if vinto == "no":
            fuoco.draw()
            fuocos.draw()
            fuocod.draw()
        if vinto == "si":
            screen.draw.text("VINTO", (250, 250), color="yellow", fontsize=40)
        screen.draw.text("Boss Vita: " + str(int(bossvita)), (20, 20), color="red", fontsize=40)
        if boss.colliderect(j) or fuoco.colliderect(j) or fuocos.colliderect(j) or fuocod.colliderect(j):
            g = 1
        if g == 1:
            if not death_played:
                sounds.morte.play()
                death_played = True
            fuocol = 10000000000000
            cielo.draw()
            gamend.draw()
            j1.draw()
            sg.draw()
            crs  = "no"
            crs1 = "no"
            crs2 = "no"
            crs3 = "no"
            letto = "no"
            pistola_presa = "no"
            music.stop()
            music.play("game")
            if keyboard.P:
                g=0
                j.pos = (50, 438)
                pistola.pos = (300,438)
                mode = "menu"
                death_played = False

    if mode == "crediti":
        cielo.draw()
        crediti.draw()
        close.draw()

def update(dt):
    global pistola_presa, letto, crediti, fuocol, l,bosss,sboss,fuocos,fuocod,bossvita,vinto,j,fuoco,cielo,mode
    # --- Movimento del fuoco ---
    fuocod.x += 5
    fuocos.x -= 5
    if mode == "lv3" and bosss == "on":
     if mode == "lv3" and bosss == "on":
        global boss_music_playing
        if not boss_music_playing:
            music.stop()
            music.play("boss")
            boss_music_playing = True
    if fuoco.x <= -20:
        animate(fuoco, duration=2, pos=(520, 438), tween='accelerate')
    elif fuoco.x >= 520:
        animate(fuoco, duration=2, pos=(-20, 438), tween='accelerate')
    if bossvita == 0:
        boss.pos = (1000,1000)
        fuoco.pos = (1000,1000)
        fuocos.pos = (1000,1000)
        fuocod.pos = (1000,1000)
        vinto = "si"
    if letto == "si":
        if fuoco.x <= -20:
            animate(fuoco, duration=2, pos=(520, fuocol), tween='accelerate')
        elif fuoco.x >= 520:
            animate(fuoco, duration=2, pos=(-20, fuocol), tween='accelerate')
        if crs=="si" and crs1=="si" and crs2=="si" and crs3=="si" and g==0:
            fuoco.pos = (500,150)
    elif mode == "lv2":
        if fuoco.y == 438:
            fuoco.y = 150
        if fuoco.x <= -20:
            animate(fuoco, duration=2, pos=(520, 150), tween='accelerate')
        elif fuoco.x >= 520:
            animate(fuoco, duration=2, pos=(-20, 150), tween='accelerate')
        if j.x >= 230 and l == 150:
            j.x = 229
    if mode == "lv4":
        if j.x >= 230 and l == 150:
            j.x = 229
        if pulsante_full.image == "pulsante_full_2":
            if fuoco.x <= -20:
                animate(fuoco, duration=2, pos=(520, 150), tween='accelerate')
            elif fuoco.x >= 520:
                animate(fuoco, duration=2, pos=(-20, 150), tween='accelerate')
            
    if mode == "bonus":
        j.angle += 2
        cielo.angle += 3
        cr.angle +=4
        cr1.angle +=5
        cr2.angle +=6
        cr3.angle +=7
        pistola.angle += 8
            
            
            

    # --- Movimento del personaggio ---
    if (keyboard.D or keyboard.RIGHT) and j.x < 502:
        j.x += 5
        if keyboard.LSHIFT and j.x < 502:
            j.x += 10
    if (keyboard.A or keyboard.LEFT) and j.x > 0:
        j.x -= 5
        if keyboard.LSHIFT and j.x > 0:
            j.x -= 10

    # --- Raccolta pistola ---
    if pistola.colliderect(j) and keyboard.E:
        pistola_presa = "si"
        letto = "si"
    if pistola_presa == "si":
        pistola.pos = (j.x + 40, j.y + 10)
    if pistola_presa == "no":
        fuoco.y = 1000

    # --- Animazione crediti (scroll verso l'alto) ---
    if mode == "crediti":
        crediti.y -= 1
        if crediti.y < -100:
            crediti.y = 740

def on_key_down(key):
    global jump_status, l,fuoco,fuocol,j
    if (keyboard.W or keyboard.UP or keyboard.space) and jump_status == "of":
        sounds.jump.play()
        print("premuto w o freccnta in su...")
        jump()
    # --- TELEPORT con E nel livello 2 ---
    if keyboard.E and mode == "lv2" and g == 0:
        if j.colliderect(p):
            sounds.teleport.play()
            # Teletrasporta da p (alto) a p1 (basso)
            l = 438  # Altezza caduta terreno basso
            j.pos = (p1.x, 438)  # Posizione esatta su p1
            print("Teletrasporto da p a p1")
        elif j.colliderect(p1):
            sounds.teleport.play()
            # Teletrasporta da p1 (basso) a p (alto)
            l = 150  # Altezza caduta piattaforma alta
            j.pos = (p.x, 150)  # Posizione esatta su p
            print("Teletrasporto da p1 a p")
    if keyboard.E and mode == "lv4" and g == 0:
        if j.colliderect(p):
            sounds.teleport.play()
            # Teletrasporta da p (alto) a p1 (basso)
            l = 438  # Altezza caduta terreno basso
            j.pos = (p1.x, 438)  # Posizione esatta su p1
            print("Teletrasporto da p a p1")
        elif j.colliderect(p1):
            sounds.teleport.play()
            # Teletrasporta da p1 (basso) a p (alto)
            l = 150  # Altezza caduta piattaforma alta
            j.pos = (p.x, 150)  # Posizione esatta su p
            print("Teletrasporto da p1 a p")
def on_mouse_down(button, pos):
    global mode, pistola_presa, crs, crs1, crs2, crs3 , bossvita,sboss,boss
    if button == mouse.LEFT and play.collidepoint(pos) and mode == "menu":
        print("cliccato tasto play...")
        mode = "game"
    if button == mouse.LEFT and credit.collidepoint(pos) and mode == "menu":
        print("cliccato tasto credit...")
        mode = "crediti"
    if button == mouse.LEFT and close.collidepoint(pos) and mode == "crediti":
        print("cliccato tasto close x...")
        mode = "menu"

    # sparo ai nemici
    if button == mouse.LEFT and pistola_presa == "si" and mode == "game":
        if cr.collidepoint(pos): 
            cr.pos =(1000,1000)
            crs = "si"
            sounds.pistola.play()
     
        if cr1.collidepoint(pos):
            cr1.pos =(1000,1000)
            crs1 = "si"
            sounds.pistola.play()

        if cr2.collidepoint(pos):
            cr2.pos =(1000,1000)
            crs2 = "si"
            sounds.pistola.play()

        if cr3.collidepoint(pos):
            cr3.pos =(1000,1000)
            crs3 = "si"
            sounds.pistola.play()

    if button == mouse.LEFT and pistola_presa == "si" and mode == "bonus":
        if cr.collidepoint(pos): 
            cr.pos =(1000,1000)
            crs = "si"
            sounds.pistola.play()

        if cr1.collidepoint(pos):
            cr1.pos =(1000,1000)
            crs1 = "si"
            sounds.pistola.play()

        if cr2.collidepoint(pos):
            cr2.pos =(1000,1000)
            crs2 = "si"
            sounds.pistola.play()

        if cr3.collidepoint(pos):
            cr3.pos =(1000,1000)
            crs3 = "si"
            sounds.pistola.play()

    if button == mouse.LEFT and pistola_presa == "si" and mode == "lv2":
        if l == 150:
            if cr.collidepoint(pos): 
                cr.pos =(1000,1000)
                crs = "si"
                sounds.pistola.play()

            if cr1.collidepoint(pos):
                cr1.pos =(1000,1000)
                crs1 = "si"
                sounds.pistola.play()



        if cr2.collidepoint(pos):
            cr2.pos =(1000,1000)
            crs2 = "si"
            sounds.pistola.play()

        if cr3.collidepoint(pos):
            cr3.pos =(1000,1000)
            crs3 = "si"
            sounds.pistola.play()

    if button == mouse.LEFT and pistola_presa == "si" and mode == "lv3":
        if boss.collidepoint(pos):
                sbosss()
                bossvita -= 1
                sounds.pistola.play()
    if button == mouse.LEFT and pistola_presa == "si" and mode == "lv4":
        if cr.image == "cr":
            if cr.collidepoint(pos): 
                cr.pos =(1000,1000)
                crs = "si"
                sounds.pistola.play()
        if cr1.image == "cr":
            if cr1.collidepoint(pos):
                cr1.pos =(1000,1000)
                crs1 = "si"
                sounds.pistola.play()
        if cr2.image == "cr":
            if cr2.collidepoint(pos): 
                cr2.pos =(1000,1000)
                crs2 = "si"
                sounds.pistola.play()
        if cr3.image == "cr":
            if cr3.collidepoint(pos):
                cr3.pos =(1000,1000)
                crs3 = "si"
                sounds.pistola.play()
        if button == mouse.LEFT and pistola_presa == "si" and mode == "lv4" and pulsante_full.collidepoint(pos):
            pulsante_full.image = "pulsante_full_2"
            cr.image = "cr"
            cr1.image = "cr"
            cr2.image = "cr"
            cr3.image = "cr"
            fuoco.y = 150
            fuoco.x = 520
            fuocol = 150
            sounds.ding.play()

pgzrun.go()