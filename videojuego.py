"""
Platformer Game

python -m arcade.examples.platform_tutorial.04_user_control
"""
from pickle import FALSE
import arcade
import random
import json
import math
import arcade.gui
import os
import re

#autor: Pavel Lage Santos

# Constants
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 800
WINDOW_TITLE = "Cajas & Plataformas"

# Constants used to scale our sprites from their original size
TILE_SCALING = 0.5

# Movement speed of player, in pixels per frame
PLAYER_MOVEMENT_SPEED = 5

def obtener_ultimo_escenario():
    ficheros=os.listdir(".\\escenarios")
    mayor=0
    numero=1
    for fichero in ficheros:
        #print(fichero)
        cadena_numero= re.findall(r'\d+', fichero)
        if len(cadena_numero)>0:
            numero= int(cadena_numero[0])
            if numero> mayor:
                mayor=numero
    return mayor
       
            
    
            

def toresource(path_str):
    try:
        parts = path_str.split('resources\\assets\\')
        return f":resources:{parts[1]}"
        #return f":resources:{str.split('resources\\assets\\')[1]}"
    except Exception:
        #return path_str
        parts=path_str.split('videojuego\\assets')
        print(f"{parts}--------------------------------------------------------------------------------------------------------------")
        return f".\\assets{parts[1]}"



class Portada(arcade.View):
    def __init__(self, juego):
        super().__init__()
        self.juego = juego
        self.controles_view=ControlesMenu(self)
        
        # --- Configuración de GUI ---
        
        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        self.v_box = arcade.gui.UIBoxLayout()
        label = arcade.gui.UILabel(text="Cajas & Plataformas", font_size=40, text_color=arcade.color.WHITE,width=100,height=100)
        continuar= arcade.gui.UIFlatButton(text="Empezar donde lo dejé", width=200)
        empezar=arcade.gui.UIFlatButton(text="Empezar de cero", width=200)
        self.v_box.add(label)
        self.v_box.add(empezar)

        controles_button = arcade.gui.UIFlatButton(text="Controles", width=200)
        self.v_box.add(controles_button)
        self.v_box.add(continuar)
        self.v_box.add(empezar)


        

        @controles_button.event("on_click")
        def on_click_controles(event):
            self.window.show_view(self.controles_view)
            self.manager.disable() # Desactivar GUI al salir

        @continuar.event("on_click")
        def on_click_continuar(event):
             
             
             self.window.show_view(juego)
             self.manager.disable() # Desactivar GUI al salir

        @empezar.event("on_click")
        def on_click_empezar(event):
             
             self.juego.borrar_progreso()
             self.window.show_view(juego)
             self.manager.disable() # Desactivar GUI al salir
        


        
        # Crear un panel vertical para botones
        self.manager.add(
            arcade.gui.UIAnchorLayout(
                children=[self.v_box]
            )
        )
        

    def on_draw(self):
        self.clear()
        # Dibujar la vista del juego de fondo
        
        
        # Dibujar un filtro oscuro
        
        
        # Dibujar GUI
        self.manager.draw()

    
    
    def on_show_view(self):
        """This is run once when we switch to this view"""
        arcade.set_background_color(arcade.color.AFRICAN_VIOLET)

        # Enable the UIManager when the view is showm.
        self.manager.enable()

class GameOver(arcade.View):
        
    def __init__(self, game_view):
        super().__init__()
        self.game_view = game_view
        
        # --- Configuración de GUI ---

        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        self.v_box = arcade.gui.UIBoxLayout()
        label = arcade.gui.UILabel(text="GameOver", font_size=40, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        label = arcade.gui.UILabel(text=f"Puntuacion:{self.game_view.puntuacion}", font_size=30, text_color=arcade.color.WHITE)
        
        
        # Crear un panel vertical para botones
        self.manager.add(
            arcade.gui.UIAnchorLayout(
                children=[self.v_box]
            )
        )
        

        # Botón Salir
        quit_button = arcade.gui.UIFlatButton(text="Salir", width=200)
        self.v_box.add(quit_button)

        reintentar = arcade.gui.UIFlatButton(text="Reintentar", width=200)
        self.v_box.add(reintentar)
        
        @quit_button.event("on_click")
        def on_click_quit(event):
            self.game_view.guardar
            arcade.exit()

    def on_draw(self):
        self.clear()
        # Dibujar la vista del juego de fondo
        
        
        # Dibujar un filtro oscuro
        
        
        # Dibujar GUI
        self.manager.draw()

    def on_key_press(self, key, _modifiers):
        if key == arcade.key.ESCAPE:
            # Reanudar con ESC
            self.window.show_view(self.pausa_menu)
            self.manager.disable()
    
    def on_show_view(self):
        """This is run once when we switch to this view"""
        arcade.set_background_color(arcade.color.AFRICAN_VIOLET)

        # Enable the UIManager when the view is showm.
        self.manager.enable()













class ControlesMenu(arcade.View):
        
    def __init__(self, pausa_menu):
        super().__init__()
        self.pausa_menu = pausa_menu
        
        # --- Configuración de GUI ---

        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        self.v_box = arcade.gui.UIBoxLayout()
        label = arcade.gui.UILabel(text="Moverse a la izquierda: A", font_size=30, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        label = arcade.gui.UILabel(text="Moverse a la derecha: D", font_size=30, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        label = arcade.gui.UILabel(text="Coger caja: Click izquierdo", font_size=30, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        label = arcade.gui.UILabel(text="Poner caja: Click derecho", font_size=30, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        label = arcade.gui.UILabel(text="Saltar: Espacio", font_size=30, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        label = arcade.gui.UILabel(text="Cambiar de item: Rueda del ratón", font_size=30, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        label = arcade.gui.UILabel(text="Pulsa escape para volver al menu de pausa", font_size=30, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        
        # Crear un panel vertical para botones
        self.manager.add(
            arcade.gui.UIAnchorLayout(
                children=[self.v_box]
            )
        )
        

    def on_draw(self):
        self.clear()
        # Dibujar la vista del juego de fondo
        
        
        # Dibujar un filtro oscuro
        
        
        # Dibujar GUI
        self.manager.draw()

    def on_key_press(self, key, _modifiers):
        if key == arcade.key.ESCAPE:
            # Reanudar con ESC
            self.window.show_view(self.pausa_menu)
            self.manager.disable()
    
    def on_show_view(self):
        """This is run once when we switch to this view"""
        arcade.set_background_color(arcade.color.AFRICAN_VIOLET)

        # Enable the UIManager when the view is showm.
        self.manager.enable()


class Lista_escenarios(arcade.View):
    def __init__(self, juego_terminado,game_view,escenario_final):
        super().__init__()
        self.juego_terminado = juego_terminado
        self.escenario_final=escenario_final
        self.game_view= game_view
        
        
        
        
        # --- Configuración de GUI ---
        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        
        # Crear un panel vertical para botones
        self.v_box = arcade.gui.UIBoxLayout()
        
       
        
     
        label = arcade.gui.UILabel(text="Elige un escenario", font_size=20, text_color=arcade.color.WHITE)
        self.v_box.add(label)

        slider = arcade.gui.UISlider(value=escenario_final, min_value=1, max_value=escenario_final, 
                               width=300, height=50, step=1)


        
        elegido = arcade.gui.UILabel(text=f"{escenario_final}", font_size=20, text_color=arcade.color.WHITE)
        self.v_box.add(elegido)


        empezar= arcade.gui.UIFlatButton(text="JUGAR", width=200)



        @slider.event("on_change")
        def on_change_slider(event):
            
            elegido.text=f"{int(event.new_value)}"


        @empezar.event("on_click")
        def on_click_empezar(event):
             print(slider.value)
             game_view.escenario=int(slider.value)
             game_view.setup(int(slider.value))
             self.window.show_view(game_view)
             self.manager.disable() # Desactivar GUI al salir

            

        
        
        
        
        # Add to manager
        self.v_box.add(slider)
        self.v_box.add(empezar)

    
    
        
        # Botón Reanudar
        resume_button = arcade.gui.UIFlatButton(text="Volver", width=200)
        self.v_box.add(resume_button)

        
        
        @resume_button.event("on_click")
        def on_click_resume(event):
            self.window.show_view(self.juego_terminado)
            self.manager.disable() # Desactivar GUI al salir

       

       

        # Añadir panel al administrador
        self.manager.add(
            arcade.gui.UIAnchorLayout(
                children=[self.v_box]
            )
        )

    def on_draw(self):
        self.clear()
        
        # Dibujar GUI
        self.manager.draw()

    def on_key_press(self, key, _modifiers):
        if key == arcade.key.ESCAPE:
            # Reanudar con ESC
            self.window.show_view(self.game_view)
            self.manager.disable()
    
    def on_show_view(self):
        """This is run once when we switch to this view"""
        
        #arcade.draw_lrbt_rectangle_filled(left=0,   right=WINDOW_WIDTH,   bottom=0,   top=WINDOW_HEIGHT,   texture=self.background

        arcade.set_background_color(arcade.color.GRAY_BLUE)

        # Enable the UIManager when the view is showm.
        self.manager.enable()


class Juego_completado(arcade.View):
    def __init__(self, game_view,puntuacion,escenario_final):
        super().__init__()
        self.game_view = game_view
        self.lista_escenarios = Lista_escenarios(self, game_view,escenario_final)

        
        self.puntuacion= puntuacion
        
        # --- Configuración de GUI ---
        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        
        # Crear un panel vertical para botones
        self.v_box = arcade.gui.UIBoxLayout()
        
       
        label = arcade.gui.UILabel(text="¡JUEGO COMPLETADO!", font_size=40, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        label = arcade.gui.UILabel(text=f"Puntuacion: {self.puntuacion}", font_size=24, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        
        # Botón Reanudar
        resume_button = arcade.gui.UIFlatButton(text="Lista de escenarios", width=200)
        self.v_box.add(resume_button)

        creativo = arcade.gui.UIFlatButton(text="Modo creativo", width=200)
        self.v_box.add(creativo)



        
        
        @resume_button.event("on_click")
        def on_click_resume(event):
            self.window.show_view(self.lista_escenarios)
            self.manager.disable() # Desactivar GUI al salir

        @creativo.event("on_click")
        def on_click_resume(event):
    
            self.game_view.activar_creativo()
            self.window.show_view(self.lista_escenarios)
            self.manager.disable() # Desactivar GUI al salir
            
            
       

        # Botón Salir
        quit_button = arcade.gui.UIFlatButton(text="Salir", width=200)
        self.v_box.add(quit_button)
        
        @quit_button.event("on_click")
        def on_click_quit(event):
            
            arcade.exit()

        # Añadir panel al administrador
        self.manager.add(
            arcade.gui.UIAnchorLayout(
                children=[self.v_box]
            )
        )

    def on_draw(self):
        self.clear()
        
        # Dibujar GUI
        self.manager.draw()

    def on_key_press(self, key, _modifiers):
        if key == arcade.key.ESCAPE:
            # Reanudar con ESC
            self.window.show_view(self.game_view)
            self.manager.disable()
    
    def on_show_view(self):
        """This is run once when we switch to this view"""
        
        #arcade.draw_lrbt_rectangle_filled(left=0,   right=WINDOW_WIDTH,   bottom=0,   top=WINDOW_HEIGHT,   texture=self.background

        arcade.set_background_color(arcade.color.GRAY_BLUE)

        # Enable the UIManager when the view is showm.
        self.manager.enable()





class Pausa(arcade.View):
    def __init__(self, game_view):
        super().__init__()
        self.game_view = game_view
        self.controles_view = ControlesMenu(self)
        escenario_final=game_view.escenario_final
        self.lista_escenarios = Lista_escenarios(self, game_view,escenario_final)
        
        # --- Configuración de GUI ---
        self.manager = arcade.gui.UIManager()
        self.manager.enable()
        
        # Crear un panel vertical para botones
        self.v_box = arcade.gui.UIBoxLayout()
        
        # Etiqueta de pausa
        label = arcade.gui.UILabel(text="JUEGO PAUSADO", font_size=30, text_color=arcade.color.WHITE)
        self.v_box.add(label)
        
        # Botón Reanudar
        resume_button = arcade.gui.UIFlatButton(text="Reanudar", width=200)
        self.v_box.add(resume_button)

        controles_button = arcade.gui.UIFlatButton(text="Controles", width=200)
        self.v_box.add(controles_button)

        guardar_escenario = arcade.gui.UIFlatButton(text="Guardar escenario", width=200)
        if game_view.modo_creativo == True:
            self.v_box.add(guardar_escenario)

        crear_escenario = arcade.gui.UIFlatButton(text="Crear nuevo escenario", width=200)
        if game_view.modo_creativo == True:
            self.v_box.add(crear_escenario)
            


        desactivar_creativo = arcade.gui.UIFlatButton(text="Desactivar modo creativo", width=200)
        if game_view.modo_creativo == True:
            self.v_box.add(desactivar_creativo)

        lista = arcade.gui.UIFlatButton(text="Lista de escenarios", width=200)
        if game_view.modo_creativo == True:
            self.v_box.add(lista)
            
        @lista.event("on_click")
        def on_click_resume(event):
            self.window.show_view(self.lista_escenarios)
            self.manager.disable() # Desactivar GUI al salir
        
        @crear_escenario.event("on_click")
        def on_click_resume(event):
            self.crear_nuevo_escenario()
            self.window.show_view(self.lista_escenarios)
            self.manager.disable() # Desactivar GUI al salir

        @desactivar_creativo.event("on_click")
        def on_click_resume(event):
            self.game_view.modo_creativo= False
            self.window.show_view(self.lista_escenarios)
            self.manager.disable() # Desactivar GUI al salir
        
        @resume_button.event("on_click")
        def on_click_resume(event):
            self.window.show_view(self.game_view)
            self.manager.disable() # Desactivar GUI al salir


        @guardar_escenario.event("on_click")
        def on_click_resume(event):
            self.game_view.guardar_mapa() #hacer funcion de guardar escenario y referenciarla aqui
            self.window.show_view(self.game_view)
            self.manager.disable() 

        @controles_button.event("on_click")
        def on_click_controles(event):
            self.window.show_view(self.controles_view)
            self.manager.disable() # Desactivar GUI al salir

        # Botón Salir
        quit_button = arcade.gui.UIFlatButton(text="Salir", width=200)
        self.v_box.add(quit_button)
        
        @quit_button.event("on_click")
        def on_click_quit(event):
            self.game_view.guardar
            arcade.exit()

        # Añadir panel al administrador
        self.manager.add(
            arcade.gui.UIAnchorLayout(
                children=[self.v_box]
            )
        )

    def on_draw(self):
        self.clear()
        # Dibujar la vista del juego de fondo
        
        
        # Dibujar un filtro oscuro
        
        
        # Dibujar GUI
        self.manager.draw()

    def on_key_press(self, key, _modifiers):
        if key == arcade.key.ESCAPE:
            # Reanudar con ESC
            self.window.show_view(self.game_view)
            self.manager.disable()
    
    def on_show_view(self):
        """This is run once when we switch to this view"""
        arcade.set_background_color(arcade.color.DARK_BLUE_GRAY)

        # Enable the UIManager when the view is showm.
        self.manager.enable()
    
    def crear_nuevo_escenario(self):
        with open(f"./escenarios/escenario{self.game_view.escenario_final+1}.json","w") as f:
            f.write("[]")






def cargar_mapa(archivo):

    try:
        with open(archivo, "r") as f:
            objetos= json.load(f)
        return objetos
    except Exception:
        objetos=[]
        bloques=["tierra","hierba","enemigo","fin","moneda", "madera"]
        objetos.append([64,-3,bloques[1]])
        for i in range (0,random.randint(70,100)):
            
           objetos.append([random.randint(0,20)*64,random.randint(0,10)*64,bloques[random.randint(0,len(bloques)-1)]])
        return objetos
        

class Item:
    def __init__(self,tipo,cantidad,forma):
        self.tipo = tipo
        self.cantidad = cantidad
        self.forma=forma
    def __eq__(self, otro):
        return self.tipo.texture.file_path == otro.tipo.texture.file_path
    
    def __repr__(self):
        return(f"tipo: {self.tipo.texture.file_path} cantidad:{self.cantidad}")

    def to_dict(self):
        #return {"tipo":str(self.tipo.texture.file_path),"cantidad":self.cantidad,"forma":self.forma}   #hacer un to resource
        return {"tipo":toresource(str(self.tipo.texture.file_path)),"cantidad":self.cantidad,"forma":self.forma}
    @staticmethod
    def from_dict(diccionario):
        return Item(arcade.Sprite(diccionario["tipo"]),diccionario["cantidad"],diccionario["forma"])


class Inventario:
    def __init__(self,items):
            self.items=items
            self.seleccionado=0
    """
    def anadir(self,otroitem):
        if len(self.items)== 0:
            self.items.append(otroitem)
        else:
            for item in self.items:
                if item == otroitem:
                    item.cantidad += 1
                else:
                    self.items.append(otroitem)
    """
    def anadir(self, otroitem):
        # Buscamos si ya existe un item del mismo tipo
        for item in self.items:
            if item == otroitem:
                item.cantidad += otroitem.cantidad # Sumamos la cantidad recibida
                return # Salimos del método tras encontrarlo
        
        # Si el bucle termina sin retornar, es que el item es nuevo
        self.items.append(otroitem)

    def to_dict(self):
        lista=[]
        for item in self.items:
            lista.append(item.to_dict())
        return lista

    @staticmethod
    def from_dict(lista):
        items=[]
        
        for item in lista:
            print(item)
            print("-------------------------------------------------")
            items.append(Item.from_dict(item))
        print(items)


        return Inventario(items)

    def quitar(self,otroitem):
        for i in range(len(self.items)):
            if self.items[i].tipo == otroitem.tipo:
                self.items[i].cantidad -= 1
                print(f"Cantidad={self.items[i].cantidad}")     #error de fuera de limites a veces al saltar e intentar poner un bloque
                if(self.items[i].cantidad==0):
                    self.items.pop(i)
            #else:
                #self.items.append(otroitem)
     
    def __str__(self):
        cadena=""
        if self.items !=  []:
            for item in self.items:
                nombre = (str(item.tipo.texture.file_path).split('\\')[-1]).split("_")[0] +" x" +str(item.cantidad)
                cadena += nombre
        else:
            cadena = "No tengo Nada en el Inventario"
        return cadena

    def obtener_seleccionado(self):
        if self.items != []:
            return str(self.items[self.seleccionado].tipo.texture.file_path).split('\\')[-1].split("_")[0].split('.')[0] +" x" +str(self.items[self.seleccionado].cantidad)
        else:
           return "No tengo Nada en el Inventario"
            
def obtener_datos_partida():
        try:
            with open("saves/save.json", "r") as f:
                datos = json.load(f)
            return datos
        except Exception:
            return {"escenario":1,"puntuacion":0,"inventario":[]}



class Personaje_animado(arcade.Sprite):
    def __init__(self):
        super().__init__()
        # Cargar texturas para la animación
        self.textures = []
       
        for i in range(8):
            texture = arcade.load_texture(f":resources:images/animated_characters/female_adventurer/femaleAdventurer_walk{i}.png")
            self.textures.append(texture)
        texture = arcade.load_texture(f":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png")
        self.textures.append(texture)
        texture = arcade.load_texture(f":resources:images/animated_characters/female_adventurer/femaleAdventurer_jump.png")
        self.textures.append(texture)

        self.cur_texture = 0
        self.set_texture(self.cur_texture)
        self.time_elapsed = 0
        self.andar= len(self.textures)-1
        self.velocidad=5
        self.lento=2.5
    def update(self, delta_time):
        
        if self.change_x != 0:
            
                

            self.time_elapsed += delta_time
            # Cambiar frame cada 0.1 segundos
            if self.time_elapsed > 0.1:
                self.cur_texture = (self.cur_texture + 1) % self.andar
                self.set_texture(self.cur_texture)
                
                self.time_elapsed = 0
        elif self.change_y >0:
            self.time_elapsed += delta_time
            # Cambiar frame cada 0.1 segundos
            if self.time_elapsed > 0.1:
                self.set_texture(len(self.textures)-1)
        else:

            self.set_texture(len(self.textures)-2)




class GameView(arcade.View):
    """
    Main application class.
    """


    def __init__(self):
        #----------------------------------------------------------------------SONIDOS-------------------------------------------------------------------
        
        self.eliminado = arcade.load_sound("assets\\sonidos\\eliminado.mp3")
        self.sonido_moneda = arcade.load_sound("assets\\sonidos\\moneda.mp3")
        self.escenario_superado = arcade.load_sound("assets\\sonidos\\escenario_superado.mp3")
        self.sonido_suerte = arcade.load_sound("assets\\sonidos\\sonido_suerte.mp3")
        self.matar_enemigo = arcade.load_sound("assets\\sonidos\\matar_enemigo.mp3")
        self.romper_caja = arcade.load_sound("assets\\sonidos\\crujido_madera.mp3")
        self.sonido_arbusto = arcade.load_sound("assets\\sonidos\\arbusto.mp3")

        # Call the parent class and set up the window
        #super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
        super().__init__()

        # Variable to hold our texture for our player
        self.player_texture = arcade.load_texture(
            ":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png"
        )
     

        datos_partida= obtener_datos_partida()
        print(datos_partida["inventario"])
        # Separate variable that holds the player sprite
        #self.player_sprite = arcade.Sprite(self.player_texture)
        #self.player_sprite = arcade.Sprite(self.player_texture)
        self.player_sprite=Personaje_animado()
        self.player_sprite.center_x = 64
        self.player_sprite.center_y = 128
        self.player_sprite.scale=TILE_SCALING*1.7
        self.puntos=datos_partida["puntuacion"]
        #self.puntos=obtener_datos_partida()[1]
        self.ultimaTeclaPulsada=None
        self.camara=arcade.Camera2D()
        self.ultima_coordena_clic=None
        self.debug = False
        self.volar_en_debug=False
        self.mousey=0
        self.mousex=0
        self.terminado= False
        self.modo_creativo=False
        self.velocidad_Max_Nubes=-0.2
        self.velocidad_Min_Nubes=-0.1
        self.colisionado=False
        
        

        
        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player_sprite)
        self.inventario= Inventario.from_dict(datos_partida["inventario"])
        print()
        self.escenario=datos_partida["escenario"]
        #self.escenario=obtener_datos_partida()[0]
        self.superado=False
        #self.activar_creativo()


        
        self.cajas = arcade.SpriteList(use_spatial_hash=True)
        self.monedas = arcade.SpriteList(use_spatial_hash=True)
        self.hierba = arcade.SpriteList(use_spatial_hash=True)
        self.enemigos = arcade.SpriteList()
        self.fin = arcade.SpriteList()
        self.nubes = arcade.SpriteList()
        self.suerte= arcade.SpriteList()
        self.proyectiles= arcade.SpriteList()
        self.plataformas_moviles=arcade.SpriteList(use_spatial_hash=True)
        self.agua= arcade.SpriteList()
        self.tierra= arcade.SpriteList(use_spatial_hash=True)
        self.montañas= arcade.SpriteList(use_spatial_hash=True)
        self.arbustos=arcade.SpriteList()
        self.escenario_final=obtener_ultimo_escenario()
        
        

        


        #aqui se carga el mapa del nivel
        self.espaciado=128*TILE_SCALING
        """
        for x in range(0, 1250, self.espaciado):
            wall = arcade.Sprite(":resources:images/tiles/grassMid.png", scale=TILE_SCALING)
            wall.center_x = x
            wall.center_y = 0
            self.hierba.append(wall)
        """
        
        if self.debug == False:
            mapa= cargar_mapa(f"escenarios/escenario{self.escenario}.json")
        else:
            mapa=cargar_mapa("escenarios/escenarioDebug.json")
        for bloque in mapa:
            match bloque[2]:
                case "hierba":
                    wall = arcade.Sprite(":resources:images/tiles/grassMid.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.hierba.append(wall)
                case "madera":
                    wall = arcade.Sprite(":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.cajas.append(wall)

                case "tierra":
                    wall = arcade.Sprite(":resources:images/tiles/grassCenter.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.tierra.append(wall)
                case "moneda":
                    wall = arcade.Sprite(":resources:images/items/gold_1.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.monedas.append(wall)
                case "enemigo":
                    wall = arcade.Sprite(":resources:images/enemies/slimeBlock.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    wall.change_x=2
                    self.enemigos.append(wall)
                case "fin":
                    wall = arcade.Sprite("assets\\texturas\\meta.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.fin.append(wall)

                case "suerte":
                    wall = arcade.Sprite("assets\\texturas\\suerte.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.suerte.append(wall)
                case "plataforma":
                    wall = arcade.Sprite(":resources:images/tiles/bridgeB.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    wall.change_x=random.randint(1,5)
                    self.plataformas_moviles.append(wall)
                case "agua":
                    wall = arcade.Sprite(":resources:images/tiles/waterTop_high.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    
                    self.agua.append(wall)

                case "nube":
                    wall = arcade.Sprite("assets\\texturas\\nube.png", scale= random.uniform(TILE_SCALING,TILE_SCALING*2))
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    wall.change_x=random.uniform(self.velocidad_Max_Nubes,self.velocidad_Min_Nubes)
                    self.nubes.append(wall)
                
                case "arbusto":
                    wall = arcade.Sprite(":resources:images/tiles/bush.png", scale= random.uniform(TILE_SCALING,TILE_SCALING*2))
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    
                    self.arbustos.append(wall)



        

        # Put some crates on the ground
        # This shows using a coordinate list to place sprites
        """
        coordinate_list = [[512, self.espaciado], [256, self.espaciado], [768, self.espaciado]]

        for coordinate in coordinate_list:
            # Add a crate on the ground
            wall = arcade.Sprite(
               ":resources:images/items/gold_1.png", scale=TILE_SCALING
            )
            
            wall.position = coordinate
            self.monedas.append(wall)
            """

        # Create a Simple Physics Engine, this will handle moving our
        # player as well as collisions between the player sprite and
        # whatever SpriteList we specify for the walls.
        self.colisiones=[self.cajas,self.hierba,self.plataformas_moviles,self.tierra]                  #al añadir un bloque colisionable añadirlo aqui--------------------------------------------------------------------------------
        if (self.debug == False or self.volar_en_debug == False) and self.modo_creativo == False:
            self.physics_engine = arcade.PhysicsEnginePlatformer(
                self.player_sprite, walls=self.colisiones,  gravity_constant = 1
            )
        else:
             self.physics_engine = arcade.PhysicsEnginePlatformer(
                self.player_sprite, walls=self.colisiones,  gravity_constant = 0
            )

        self.background_color = arcade.csscolor.CORNFLOWER_BLUE
    
    #esto guarga el escenario cuando le das a guardar escenario en creativo
    def guardar_mapa(self):
        mapa=[]
        for sprite in self.cajas:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"madera"]
            mapa.append(bloque)

        for sprite in self.hierba:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"hierba"]
            mapa.append(bloque)

        for sprite in self.tierra:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"tierra"]
            mapa.append(bloque)
        
        for sprite in self.agua:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"agua"]
            mapa.append(bloque)

        for sprite in self.monedas:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"moneda"]
            mapa.append(bloque)

        for sprite in self.fin:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"fin"]
            mapa.append(bloque)
        
        for sprite in self.plataformas_moviles:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"plataforma"]
            mapa.append(bloque)

        for sprite in self.suerte:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"suerte"]
            mapa.append(bloque)

        for sprite in self.enemigos:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"enemigo"]
            mapa.append(bloque)

        for sprite in self.nubes:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"nube"]
            mapa.append(bloque)
        
        for sprite in self.arbustos:
            x=sprite.position[0]
            y=sprite.position[1]
            bloque =[x,y,"arbusto"]
            mapa.append(bloque)

        
            

        with open(f"./escenarios/escenario{self.escenario}.json","w") as f:
            json.dump(mapa,f)
    #esto activa el creativo y añade los items al inventario
    def activar_creativo(self):
        self.modo_creativo=True
        item= Item(arcade.Sprite(":resources:images/tiles/grassMid.png", scale=TILE_SCALING),100,"hierba")
        item1= Item(arcade.Sprite(":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING),100,"madera")
        item2= Item(arcade.Sprite(":resources:images/tiles/grassCenter.png", scale=TILE_SCALING),100,"tierra")
        item3= Item(arcade.Sprite(":resources:images/items/gold_1.png", scale=TILE_SCALING),100,"moneda")
        item4= Item(arcade.Sprite(":resources:images/enemies/slimeBlock.png", scale=TILE_SCALING),100,"enemigo")
        item5= Item(arcade.Sprite("assets\\texturas\\meta.png", scale=TILE_SCALING),100,"fin")
        item6= Item(arcade.Sprite("assets\\texturas\\suerte.png", scale=TILE_SCALING),100,"suerte")
        item7= Item(arcade.Sprite(":resources:images/tiles/bridgeB.png", scale=TILE_SCALING),100,"plataforma")
        item8= Item(arcade.Sprite(":resources:images/tiles/waterTop_high.png", scale=TILE_SCALING),100,"agua")
        item9= Item(arcade.Sprite("assets\\texturas\\nube.png", scale=random.uniform(TILE_SCALING,TILE_SCALING*2)),100,"nube")
        item10= Item(arcade.Sprite(":resources:images/tiles/bush.png", scale=random.uniform(TILE_SCALING,TILE_SCALING*2)),100,"arbusto")


        self.inventario.anadir(item)
        self.inventario.anadir(item1)
        self.inventario.anadir(item2)
        self.inventario.anadir(item3)
        self.inventario.anadir(item4)
        self.inventario.anadir(item5)
        self.inventario.anadir(item6)
        self.inventario.anadir(item7)
        self.inventario.anadir(item8)
        self.inventario.anadir(item9)
        self.inventario.anadir(item10)
    
    def borrar_progreso(self):
        with open("./saves/save.json","w") as f:
            f.write("")
        self.escenario=1
        self.setup()

    def setup(self,escenario=0):

        if (self.debug == False or self.volar_en_debug == False) and self.modo_creativo == False:
            self.physics_engine = arcade.PhysicsEnginePlatformer(
                self.player_sprite, walls=self.colisiones,  gravity_constant = 1
            )
        else:
             self.physics_engine = arcade.PhysicsEnginePlatformer(
                self.player_sprite, walls=self.colisiones,  gravity_constant = 0
            )

        self.player_sprite.change_x=0
        self.player_sprite.change_y=0
        self.hierba.clear()
        self.monedas.clear()
        self.enemigos.clear()
        self.cajas.clear()
        self.fin.clear()
        self.suerte.clear()
        self.proyectiles.clear()
        self.plataformas_moviles.clear()
        self.agua.clear()
        self.tierra.clear()
        self.nubes.clear()
        self.arbustos.clear()
        #al añadir un bloque colisionable añadirlo aqui--------------------------------------------------------------------------------

        if self.terminado==False:
            if self.debug == False:
                mapa= cargar_mapa(f"escenarios/escenario{self.escenario}.json")
            else:
                mapa=cargar_mapa("escenarios/escenarioDebug.json")
        else:
            if self.debug == False:
                self.escenario = escenario
                mapa= cargar_mapa(f"escenarios/escenario{self.escenario}.json")
            else:
                mapa=cargar_mapa("escenarios/escenarioDebug.json")


        for bloque in mapa:
            match bloque[2]:
                case "hierba":
                    wall = arcade.Sprite(":resources:images/tiles/grassMid.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.hierba.append(wall)
                case "madera":
                    wall = arcade.Sprite(":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.cajas.append(wall)

                case "tierra":
                    wall = arcade.Sprite(":resources:images/tiles/grassCenter.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.tierra.append(wall)
                case "moneda":
                    wall = arcade.Sprite(":resources:images/items/gold_1.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.monedas.append(wall)
                case "enemigo":
                    wall = arcade.Sprite(":resources:images/enemies/slimeBlock.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    wall.change_x=2
                    self.enemigos.append(wall)
                case "fin":
                    wall = arcade.Sprite("assets\\texturas\\meta.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.fin.append(wall)
                case "suerte":
                    wall = arcade.Sprite("assets\\texturas\\suerte.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    self.suerte.append(wall)
                case "plataforma":
                    wall = arcade.Sprite(":resources:images/tiles/bridgeB.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    wall.change_x=random.randint(1,5)
                    self.plataformas_moviles.append(wall)
                case "agua":
                    wall = arcade.Sprite(":resources:images/tiles/waterTop_high.png", scale=TILE_SCALING)
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    
                    self.agua.append(wall)
                case "nube":
                    wall = arcade.Sprite("assets\\texturas\\nube.png", scale= random.uniform(TILE_SCALING,TILE_SCALING*2))
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    wall.change_x=random.uniform(self.velocidad_Max_Nubes,self.velocidad_Min_Nubes)
                   
                    self.nubes.append(wall)
                case "arbusto":
                    wall = arcade.Sprite(":resources:images/tiles/bush.png", scale= random.uniform(TILE_SCALING,TILE_SCALING*2))
                    wall.center_x = bloque[0]
                    wall.center_y = bloque[1]
                    
                    self.arbustos.append(wall)
                #al añadir un bloque colisionable añadirlo aqui--------------------------------------------------------------------------------   

        self.player_sprite.center_x=64
        self.player_sprite.center_y=128
        if self.superado==False:
            self.puntos = 0
        self.superado=False
        
        """Set up the game here. Call this function to restart the game."""
        
    def morir(self):
        arcade.play_sound(self.eliminado)
        #self.window.show_view(GameOver(self))
        self.setup()

    def coger_moneda(self):
        arcade.play_sound(self.sonido_moneda)
        self.puntos+=1

    def superar_escenario(self):
        arcade.play_sound(self.escenario_superado)
        self.superado=True
        
        if self.escenario+1 > self.escenario_final:
            pausa = Juego_completado(self,self.puntos,self.escenario_final)
            self.window.show_view(pausa)
        else:
            self.escenario += 1
        self.guardar()
        self.setup()

    
        


    def guardar(self):
        with open("saves/save.json", "w") as f:
            datos={"escenario":self.escenario,"puntuacion":self.puntos,"inventario":self.inventario.to_dict()}

            json.dump(datos,f)

    
#-----------------------------------------------------------------DIBUJADO----------------------------------------------------------------------
    def on_draw(self):
        """Render the screen."""
        self.clear()
        self.camara.use()
        # Clear the screen to the background color
        tamano_texto=24
        tamano_texto_inventario=15
        texto=f"Puntuación:{self.puntos}"
        texto_escenario=f"Escenario:{self.escenario}"
        distancia_interaccion= 3
        
        
       

        # Draw our sprites
        self.nubes.draw()
        self.player_list.draw()
        self.monedas.draw()
        self.hierba.draw()
        self.enemigos.draw()
        self.cajas.draw()
        self.fin.draw()
        self.tierra.draw()
        self.suerte.draw()
        self.proyectiles.draw()
        self.plataformas_moviles.draw()
        self.agua.draw()
        self.player_list.update()
        self.arbustos.draw()
        
        #al añadir un bloque colisionable añadirlo aqui--------------------------------------------------------------------------------
        posicion_raton=self.obtener_posicion_nivel_raton(self.mousex,self.mousey) 
        
        if self.calcular_distancia(self.mousex,self.mousey) < self.espaciado*distancia_interaccion: #esto dibuja un cuadrado negro si se puede colocar una caja a esa distancia
            arcade.draw_rect_outline(arcade.Rect(left = posicion_raton[0] - self.espaciado / 2 ,right=posicion_raton[0] + self.espaciado / 2,bottom = posicion_raton[1] - self.espaciado / 2, top=posicion_raton[1] + self.espaciado / 2,width=self.espaciado, height= self.espaciado, x = posicion_raton[0], y = posicion_raton[1]), color=(0,0,0)) #esto es para dibujar donde se va a colocar el bloque

        arcade.draw_text(texto, 
                         self.player_sprite.position[0]+WINDOW_WIDTH/2-tamano_texto*len(texto), 
                         self.player_sprite.position[1]+WINDOW_HEIGHT/2-self.espaciado, 
                         arcade.color.WHITE, 
                         tamano_texto,
                         anchor_x="center")
        
        texto_inventario =f"{self.inventario.obtener_seleccionado()}"
        arcade.draw_text(texto_inventario, 
                         self.player_sprite.position[0], 
                         self.player_sprite.position[1]+self.espaciado, 
                         arcade.color.WHITE, 
                         tamano_texto_inventario,
                         anchor_x="center")
        
        arcade.draw_text(texto_escenario, 
                         self.player_sprite.position[0]-self.camara.width/2+90, 
                         self.player_sprite.position[1]+WINDOW_HEIGHT/2-self.espaciado, 
                         arcade.color.WHITE, 
                         tamano_texto,
                         anchor_x="center")

        
        
        #----------------------------------------------------------------------UPDATE----------------------------------------------------------------
    def on_update(self, delta_time):
        #logica del juego

        
        self.physics_engine.update()
        self.enemigos.update()
        self.proyectiles.update()
        self.plataformas_moviles.update()
        self.cajas.update()
        self.nubes.update()

        
            
        self.camara.position=self.player_sprite.position
            
        if self.player_sprite.position[1] < -500:
            self.morir()

        for nube in self.nubes:
            if nube.position[0]< -self.camara.width/2:
                nube.position=(self.espaciado*60,nube.position[1])


        if self.modo_creativo==False:
            if arcade.check_for_collision_with_list(self.player_sprite, self.enemigos):
                self.morir()

            if arcade.check_for_collision_with_list(self.player_sprite, self.agua):
                self.morir()

            if arcade.check_for_collision_with_list(self.player_sprite, self.fin):
               self.superar_escenario()

            lista = arcade.check_for_collision_with_list(self.player_sprite, self.suerte)
            for colision in lista:
                colision.kill()
                arcade.play_sound(self.sonido_suerte)
                item= Item(arcade.Sprite("assets\\texturas\\flecha.png"),random.randint(1,2),"proyectil")
                self.inventario.anadir(item)




            if arcade.check_for_collision_with_list(self.player_sprite, self.arbustos):
                if self.colisionado==False:
                    if self.player_sprite.change_x <0:
                        self.player_sprite.change_x = -self.player_sprite.lento
                    elif self.player_sprite.change_x > 0:
                        self.player_sprite.change_x = self.player_sprite.lento
                    self.colisionado=True
                    arcade.play_sound(self.sonido_arbusto)
                    print(self.colisionado)
            else:
                if self.colisionado==True:
                    if self.player_sprite.change_x <0:
                        self.player_sprite.change_x = -self.player_sprite.velocidad
                    elif self.player_sprite.change_x > 0:
                        self.player_sprite.change_x = self.player_sprite.velocidad
                       
                    self.colisionado=False
                
            
            lista = arcade.check_for_collision_with_list(self.player_sprite, self.monedas)
            for colision in lista:
                colision.kill()
                self.coger_moneda()
                #wall = arcade.Sprite(
                #    ":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING
                #)
                #wall.position=[random.randint(0,1280),random.randint(0,720)]
                #self.wall_list.append(wall)
                #self.wall_list.draw()
                #item = Item(wall,1)
                #print(item.tipo.texture.file_path)
                #self.inventario.anadir(item)
                #print(self.inventario.items)

        plataformas = arcade.check_for_collision_with_list(self.player_sprite, self.plataformas_moviles)
        if plataformas:
            self.player_sprite.change_x = plataformas[0].change_x
        
        for enemigo in self.enemigos:
            if arcade.check_for_collision_with_lists(enemigo, [self.hierba,self.tierra]):
                enemigo.change_x *= -1
            """
            if self.calcular_distancia_objeto(enemigo.position[0],enemigo.position[1]) < self.espaciado*8:
                print(self.calcular_distancia_objeto(enemigo.position[0],enemigo.position[1]))
                if arcade.check_for_collision_with_list(enemigo, self.arbustos):
                    
                    
                    if self.colisionado==False:
                        enemigo.change_x *= 0.5
                        self.colisionado=True
                        arcade.play_sound(self.matar_enemigo)
                else:
                    if self.colisionado==True:
                        enemigo.change_x*=2  
                        self.colisionado=False
            """


            colision =  arcade.check_for_collision_with_list(enemigo, self.cajas)
            if len(colision) == 1:
                colision[0].kill()
                arcade.play_sound(self.romper_caja)
                

            if arcade.check_for_collision_with_list(enemigo, self.proyectiles):
                enemigo.kill()
                arcade.play_sound(self.matar_enemigo)

            


        for proyectil in self.proyectiles:
            if arcade.check_for_collision_with_list(proyectil, self.hierba):
                proyectil.kill()

        for plataforma in self.plataformas_moviles:
            #if arcade.check_for_collision_with_lists(plataforma, self.hierba) or arcade.check_for_collision_with_lists(plataforma, [self.plataformas_moviles,self.tierra]):
            if  arcade.check_for_collision_with_lists(plataforma, [self.hierba, self.plataformas_moviles,self.tierra]):
                plataforma.change_x *=-1
                plataforma.angle= random.randrange(-10,10)
                    

    def obtener_posicion_tecla(self,wall):
        if self.ultimaTeclaPulsada=="izquierda":
            wall.position=[self.obtener_multiplo_cercano(self.camara.position.x-self.espaciado,self.espaciado),self.obtener_multiplo_cercano(self.camara.position.y-30,self.espaciado)]
        elif self.ultimaTeclaPulsada=="derecha":
            wall.position=[self.obtener_multiplo_cercano(self.camara.position.x+self.espaciado,self.espaciado),self.obtener_multiplo_cercano(self.camara.position.y-30,self.espaciado)]
        elif self.ultimaTeclaPulsada=="abajo":
            wall.position=[self.obtener_multiplo_cercano(self.camara.position.x,self.espaciado),self.obtener_multiplo_cercano(self.camara.position.y-self.espaciado-30,self.espaciado)]
        elif self.ultimaTeclaPulsada=="arriba":
            wall.position=[self.obtener_multiplo_cercano(self.camara.position.x,self.espaciado),self.obtener_multiplo_cercano(self.camara.position.y+self.espaciado/2,self.espaciado)]

    def obtener_multiplo_cercano(self,numero, base):
    # Divide, redondea al entero más cercano y multiplica de nuevo
        return int(round(numero / base) * base)


    #------------------------------------------------------CONTROLES-----------------------------------


    def obtener_posicion_nivel_raton(self, x_raton,y_raton):
       return [self.obtener_multiplo_cercano(self.camara.position.x + (x_raton-WINDOW_WIDTH / 2 + self.espaciado) - self.espaciado,self.espaciado),self.obtener_multiplo_cercano(self.camara.position.y + (y_raton-WINDOW_HEIGHT / 2 + self.espaciado) - self.espaciado,self.espaciado)]  #esta formula tan grande es para pasar las coordenadas del raton a coordenadas del mapa
       
    def obtener_posicion_nivel_raton_escala(self, x_raton,y_raton,escala):
       distancia = self.espaciado
       return [self.obtener_multiplo_cercano(self.camara.position.x + (x_raton-WINDOW_WIDTH / 2 + distancia) - self.espaciado,self.espaciado),self.obtener_multiplo_cercano(self.camara.position.y + (y_raton-WINDOW_HEIGHT / 2 + distancia) - self.espaciado,self.espaciado)+self.espaciado/(2/escala)/2]  #esta formula tan grande es para pasar las coordenadas del raton a coordenadas del mapa

    def calcular_distancia(self,x,y):
        pos_raton= self.obtener_posicion_nivel_raton(x,y)
        cateto1 = abs(pos_raton[0]- self.player_sprite.position[0])
        cateto2 = abs(pos_raton[1]- self.player_sprite.position[1])
        hipotenusa = math.sqrt(cateto1**2+cateto2**2)
        return hipotenusa

    def calcular_distancia_objeto(self,x,y):
        
        cateto1 = abs(x- self.player_sprite.position[0])
        cateto2 = abs(y- self.player_sprite.position[1])
        hipotenusa = math.sqrt(cateto1**2+cateto2**2)
        return hipotenusa

    def calcular_angulo(self,x,y):
        pos_raton= self.obtener_posicion_nivel_raton(x,y)
        hipotenusa = self.calcular_distancia(x,y)
        cateto2 = abs(pos_raton[1]- self.player_sprite.position[1])
        seno = cateto2/hipotenusa
        rotacion= math.asin(seno)
        return rotacion
        
       



    def on_mouse_motion(self,x, y, dx, dy):
        self.mousex=x
        self.mousey=y
        



    def on_mouse_press(self, x, y, button, modifiers):
        distancia_interaccion= 3
        """
        Se llama cuando el usuario presiona un botón del ratón.
        x, y: Coordenadas del clic.
        button: Indica qué botón se presionó (izquierdo, derecho, etc.).
        modifiers: Teclas especiales presionadas (Shift, Ctrl, etc.).
        """
        pos_raton= self.obtener_posicion_nivel_raton(x,y)
        cateto1 = abs(pos_raton[0]- self.player_sprite.position[0])
        cateto2 = abs(pos_raton[1]- self.player_sprite.position[1])
        hipotenusa = math.sqrt(cateto1**2+cateto2**2)
        print(hipotenusa)
        
        if button == arcade.MOUSE_BUTTON_LEFT:
            
            if self.modo_creativo==False:
                wall = arcade.Sprite(
                    ":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING
                )
                #wall.position=[self.obtener_multiplo_cercano(self.camara.position.x-64,64),self.obtener_multiplo_cercano(self.camara.position.y,64)]
            
                if hipotenusa < self.espaciado*distancia_interaccion:
                    wall.position = pos_raton
                    bloque = arcade.check_for_collision_with_list(wall, self.cajas)
                
                    if bloque:
                        bloque[0].kill()
                    
                        item= Item(bloque[0],1,"madera")
                        self.inventario.anadir(item)
                        print(self.inventario.items)
                    
                else:
                    print("Estas demasiado lejos del bloque para romperlo")
            else:
                wall = arcade.Sprite(
                    ":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING
                )
                wall.position = pos_raton
                bloque = arcade.check_for_collision_with_lists(wall, [self.cajas,self.agua,self.enemigos,self.hierba,self.plataformas_moviles,self.monedas,self.suerte,self.fin,self.tierra,self.nubes,self.arbustos])
                if bloque:
                        bloque[0].kill()
        

        if button == arcade.MOUSE_BUTTON_RIGHT:
            if len(self.inventario.items) > 0: #si el inventario no esta vacio
                seleccionado= self.inventario.seleccionado
                resource = toresource(str(self.inventario.items[seleccionado].tipo.texture.file_path))
                #wall = arcade.Sprite(toresource(resource),scale=TILE_SCALING)
                wall = arcade.Sprite(resource,scale=TILE_SCALING)
                print(seleccionado)
                item= self.inventario.items[seleccionado] #maneja el inventario con la rueda del raton     el item es el item seleccionado
                print(item)
                if self.modo_creativo==False:
                    if hipotenusa < self.espaciado*distancia_interaccion and item.forma=="madera": #si la distancia es razonable y lo que tengo seleccionado es un bloque
                
                    
                    
                        #wall = arcade.Sprite(toresource(str(self.inventario.items[-1].tipo.texture.file_path)),scale=TILE_SCALING)
                   
                    
                    

                    

                        wall.position = self.obtener_posicion_nivel_raton(x,y)
                        if (wall.position[1])> -1:

                            if arcade.check_for_collision_with_list(wall, self.hierba) or arcade.check_for_collision_with_list(wall, self.cajas): #si no se puede colocar el bloque
                                wall.kill()
                                print("no se ha podido colocar el bloque")
                            else: #si se puede colocar el bloque
                                if (self.inventario.items[seleccionado].cantidad-1) == 0:# si es el ultimo bloque que tengo
                                    self.inventario.seleccionado=0
                                    self.inventario.quitar(item)
                                else:
                                    self.inventario.quitar(item)
                       
                                self.cajas.append(wall)
                            self.cajas.draw()
                        else:
                            print("El limite inferior para construir es 0")
                    elif item.forma== "proyectil":  #sino, si el item es un proyectil
                        wall.position= (self.player_sprite.position[0],self.player_sprite.position[1]-self.espaciado/2)
                    
                        if (self.inventario.items[seleccionado].cantidad-1) == 0:# si es el ultimo bloque que tengo
                            self.inventario.seleccionado=0
                            self.inventario.quitar(item)
                        else:
                            self.inventario.quitar(item)


                        self.proyectiles.append(wall)
                    
                            
                            
                        if self.ultimaTeclaPulsada == "D":
                             wall.change_x = self.espaciado
                        elif self.ultimaTeclaPulsada == "A":
                             wall.angle = 180
                             wall.change_x = -self.espaciado
                    else:

                        #print("No hay nada en el inventario")
                        print("Estas demasiado lejos del bloque para colocarlo") 
                else:
                    print("modo creativo")
                    resource = toresource(str(self.inventario.items[seleccionado].tipo.texture.file_path))
                    #wall = arcade.Sprite(resource,scale=TILE_SCALING)
                    bloque = self.inventario.items[seleccionado].forma

                    match bloque:
                        case "hierba":
                            wall = arcade.Sprite(":resources:images/tiles/grassMid.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            self.hierba.append(wall)
                        case "madera":
                            wall = arcade.Sprite(":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            self.cajas.append(wall)

                        case "tierra":
                            wall = arcade.Sprite(":resources:images/tiles/grassCenter.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            self.tierra.append(wall)
                        case "moneda":
                            wall = arcade.Sprite(":resources:images/items/gold_1.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            self.monedas.append(wall)
                        case "enemigo":
                            wall = arcade.Sprite(":resources:images/enemies/slimeBlock.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            wall.change_x=2
                            self.enemigos.append(wall)
                        case "fin":
                            wall = arcade.Sprite("assets\\texturas\\meta.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            self.fin.append(wall)

                        case "suerte":
                            wall = arcade.Sprite("assets\\texturas\\suerte.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            self.suerte.append(wall)
                        case "plataforma":
                            wall = arcade.Sprite(":resources:images/tiles/bridgeB.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            wall.change_x=random.randint(1,5)
                            self.plataformas_moviles.append(wall)
                        case "agua":
                            wall = arcade.Sprite(":resources:images/tiles/waterTop_high.png", scale=TILE_SCALING)
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            self.agua.append(wall)
                        case "nube":
                            wall = arcade.Sprite("assets\\texturas\\nube.png", scale= random.uniform(TILE_SCALING,TILE_SCALING*2))
                            wall.position = self.obtener_posicion_nivel_raton(x,y)
                            wall.change_x=random.uniform(self.velocidad_Max_Nubes,self.velocidad_Min_Nubes)
                            self.nubes.append(wall)
                        case "arbusto":
                            escala=random.uniform(TILE_SCALING,TILE_SCALING*2)
                            
                            wall = arcade.Sprite(":resources:images/tiles/bush.png", scale= escala)
                            wall.position = self.obtener_posicion_nivel_raton_escala(x,y,escala)
                            
                            self.arbustos.append(wall)
                        #al añadir un bloque colisionable añadirlo aqui--------------------------------------------------------------------------------


            else:
                 #print("Estas demasiado lejos del bloque para colocarlo")
                 print("No hay nada en el inventario") 
            """
            if "flecha" in toresource(str(self.inventario.items[-1].tipo.texture.file_path)):
                self.flechas.append(wall)
                angulo= self.calcular_angulo(x,y)
                print(angulo)
                wall.change_x = cateto1
                wall.change_y = cateto2  
            """

        
    

    def on_mouse_scroll(self, x, y, scroll_x, scroll_y):    #maneja el inventario con la rueda del raton
        print(f"scrolly= {scroll_y}")

        contador= self.inventario.seleccionado + abs(scroll_y)
        if contador >=  len(self.inventario.items):
            contador=0
        self.inventario.seleccionado= int(contador)

    def on_key_press(self, key, modifiers):
        """Called whenever a key is pressed."""

        if key == arcade.key.A:
            if self.colisionado:
                self.player_sprite.change_x = -self.player_sprite.lento
            else:
                self.player_sprite.change_x = -self.player_sprite.velocidad
            self.ultimaTeclaPulsada="A"
           
        elif key == arcade.key.D:
            if self.colisionado:
                self.player_sprite.change_x = self.player_sprite.lento
            else:
                self.player_sprite.change_x = self.player_sprite.velocidad
            self.ultimaTeclaPulsada="D"
            
        elif key == arcade.key.UP:
            self.ultimaTeclaPulsada="Arriba"
            if self.debug==True or self.modo_creativo == True:
                self.player_sprite.change_y = 13
        elif key == arcade.key.DOWN:
            self.ultimaTeclaPulsada="abajo"
            if self.debug==True or self.modo_creativo == True:
                self.player_sprite.change_y = -13
        elif key == arcade.key.LEFT:
            self.ultimaTeclaPulsada="izqierda"
        elif key == arcade.key.RIGHT:
            self.ultimaTeclaPulsada="derecha"
        elif key == arcade.key.C:
            if len(self.inventario.items) > 0:
                wall = arcade.Sprite(toresource(str(self.inventario.items[-1].tipo.texture.file_path)),scale=TILE_SCALING)
                item= self.inventario.items[-1]
                self.inventario.quitar(item)

                self.obtener_posicion_tecla(wall)
                if arcade.check_for_collision_with_list(wall, self.hierba):
                    wall.kill()
                    print("no se ha podido colocar el bloque")
                else:
                    self.hierba.append(wall)
                self.hierba.draw()
            else:
                print("No hay nada en el inventario") 
        
        elif key == arcade.key.R:
            wall = arcade.Sprite(
                ":resources:images/tiles/boxCrate_double.png", scale=TILE_SCALING
            )
            #wall.position=[self.obtener_multiplo_cercano(self.camara.position.x-64,64),self.obtener_multiplo_cercano(self.camara.position.y,64)]
            self.obtener_posicion_tecla(wall)
            bloque = arcade.check_for_collision_with_list(wall, self.hierba)
            if bloque:
                bloque[0].kill()
                item= Item(bloque[0],1)
                self.inventario.anadir(item)
                print(self.inventario.items)
        
        elif key == arcade.key.SPACE:
            if (self.debug == False or self.volar_en_debug == False) and self.modo_creativo==False:
                if self.physics_engine.can_jump():
                    self.player_sprite.change_y = 13
        elif key == arcade.key.ESCAPE:
           pausa = Pausa(self)
           self.window.show_view(pausa)
            
            
                

    def on_key_release(self, key, modifiers):
        """Called whenever a key is released."""

        if key == arcade.key.UP or key == arcade.key.W:
            self.player_sprite.change_y = 0
        elif key == arcade.key.DOWN or key == arcade.key.S:
            self.player_sprite.change_y = 0
        elif key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = 0
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = 0
        
        
def main():
    """Main function"""
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, "Plataformer")
    game_view = GameView()
    portada = Portada(game_view)
    
    #window.show_view(game_view)
    window.show_view(portada)
    #window = GameView()
    #window.setup()
    arcade.run()


if __name__ == "__main__":
    main()

