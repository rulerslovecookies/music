from PIL import Image
import tkinter as tk
import pygame
pygame.init()
pygame.mixer.music.load()
pygame.mixer.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
# window=tk.Tk()
# window.geometry('600x600')
# tk.Label(window,text= 'top',bg='lightgreen').pack(fill='x')
# tk.Label(window,text='middle',bg='lightblue').pack(fill='both',expand=True)
# tk.Label(window,text='bottom',bg='lightpink').pack(fill='x')