import arcade
import random



"""
Compiti per casa: La scorpacciata di Babbo Natale
Dato questo giochino come partenza, aggiungere le seguenti modifiche:
1 - Scaricare, disegnare o generare con AI un'immagine di sfondo
     e mostrarla poi come background
2 - Premendo il tasto "M", il suono verrà mutato. Premendolo di nuovo
     il suono deve tornare. Avete due possibilità: o evitate proprio
     di far partire il suono, o vi guardate come funziona play_sound
     e vedete se c'è qualcosa che vi può essere utile
3 - Contate quanti biscotti vengono raccolti, salvatelo in una variabile
4 - Mostrate con draw_text il punteggio (numero di biscotti raccolti)
5 - Fate in modo che il nuovo biscotto venga sempre creato almeno a 100 pixel
    di distanza rispetto al giocatore

6 - Ogni volta che babbo natale mangia 5 biscotti, dalla prossima volta
    in  poi verranno creati 2 biscotti per volta. Dopo averne mangiati
    altri 5, vengono creati 3 biscotti per volta, poi 4, e via dicendo

7 - (Opzionale) Ogni volta che genero un biscotto, al 3% di possibilità potrebbe essere un
         "golden cookie". Il golden cookie rimane solo 3 secondi sullo schermo
        ma vale 100 punti. 

        - Crea una nuova immagine per il golden cookie
        - Gestisci la creazione, il timer, ecc
        - Gestisci il punteggio

Fate questo esercizio in una repository su git e mandate il link al vostro account sul form
"""


import arcade
import random
import math
import time

class BabboNatale(arcade.Window):
    def __init__(self, larghezza, altezza, titolo):
        super().__init__(larghezza, altezza, titolo)
        self.babbo = None
        self.lista_babbo = arcade.SpriteList()
        self.lista_cookie = arcade.SpriteList()
        self.suono_munch = arcade.load_sound("./assets/munch.mp3")

        # Tasti premuti
        self.up_pressed = False
        self.down_pressed = False
        self.left_pressed = False
        self.right_pressed = False

        # Variabili gioco
        self.velocita = 4
        self.suono_attivo = True
        self.punteggio = 0
        self.biscotti_per_volta = 1  # numero di biscotti da generare
        self.biscotti_raccolti = 0  # conteggio per aumentare biscotti
        self.golden_cookie_chance = 0.03 
        self.lista_golden = [] 

        self.setup()

    def setup(self):
        self.babbo = arcade.Sprite("./assets/babbo.png", scale=1.0)
        self.babbo.center_x = 300
        self.babbo.center_y = 100
        self.lista_babbo.append(self.babbo)

        # Genera i biscotti iniziali
        for _ in range(self.biscotti_per_volta):
            self.crea_cookie()

    def crea_cookie(self):
        for _ in range(self.biscotti_per_volta):
            if random.random() < self.golden_cookie_chance:
                golden = arcade.Sprite("./assets/golden_cookie.png", scale=0.2)
                golden.center_x, golden.center_y = self.posizione_cookie()
                golden.timer = time.time() + 3  # scade in 3 secondi
                self.lista_cookie.append(golden)
                self.lista_golden.append(golden)
            else:
                cookie = arcade.Sprite("./assets/cookie.png", scale=0.2)
                cookie.center_x, cookie.center_y = self.posizione_cookie()
                self.lista_cookie.append(cookie)

    def posizione_cookie(self):
        """Genera posizione a almeno 100px di distanza da Babbo Natale"""
        while True:
            x = random.randint(50, 550)
            y = random.randint(50, 550)
            distanza = math.hypot(x - self.babbo.center_x, y - self.babbo.center_y)
            if distanza >= 100:
                return x, y

    def on_draw(self):
        self.clear()
        self.lista_cookie.draw()
        self.lista_babbo.draw()
        # Mostra punteggio
        arcade.draw_text(f"Punteggio: {self.punteggio}", 10, self.height - 30, arcade.color.WHITE, 20)

    def on_update(self, delta_time):
        # Movimento
        change_x = change_y = 0
        if self.up_pressed: change_y += self.velocita
        if self.down_pressed: change_y -= self.velocita
        if self.left_pressed: change_x -= self.velocita
        if self.right_pressed: change_x += self.velocita

        self.babbo.center_x += change_x
        self.babbo.center_y += change_y

        # Limiti schermo
        self.babbo.center_x = max(0, min(self.width, self.babbo.center_x))
        self.babbo.center_y = max(0, min(self.height, self.babbo.center_y))

        # Collisioni biscotti
        collisioni = arcade.check_for_collision_with_list(self.babbo, self.lista_cookie)
        if collisioni:
            for cookie in collisioni:
                # Golden cookie vale 100 punti
                if cookie in self.lista_golden:
                    self.punteggio += 100
                    self.lista_golden.remove(cookie)
                else:
                    self.punteggio += 1
                    self.biscotti_raccolti += 1
                if self.suono_attivo:
                    arcade.play_sound(self.suono_munch)
                cookie.remove_from_sprite_lists()

            # Aggiorna numero biscotti per volta ogni 5 raccolti
            if self.biscotti_raccolti >= 5:
                self.biscotti_per_volta += 1
                self.biscotti_raccolti = 0

            self.crea_cookie()

        # Rimuovi golden cookie scaduti
        ora = time.time()
        for golden in self.lista_golden[:]:
            if golden.timer < ora:
                golden.remove_from_sprite_lists()
                self.lista_golden.remove(golden)

    def on_key_press(self, tasto, modificatori):
        if tasto in (arcade.key.UP, arcade.key.W): self.up_pressed = True
        elif tasto in (arcade.key.DOWN, arcade.key.S): self.down_pressed = True
        elif tasto in (arcade.key.LEFT, arcade.key.A): self.left_pressed = True
        elif tasto in (arcade.key.RIGHT, arcade.key.D): self.right_pressed = True
        elif tasto == arcade.key.M: self.suono_attivo = not self.suono_attivo

    def on_key_release(self, tasto, modificatori):
        if tasto in (arcade.key.UP, arcade.key.W): self.up_pressed = False
        elif tasto in (arcade.key.DOWN, arcade.key.S): self.down_pressed = False
        elif tasto in (arcade.key.LEFT, arcade.key.A): self.left_pressed = False
        elif tasto in (arcade.key.RIGHT, arcade.key.D): self.right_pressed = False

def main():
    gioco = BabboNatale(600, 600, "Babbo Natale")
    arcade.run()

if __name__ == "__main__":
    main()

