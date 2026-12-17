from PIL import Image
# im = 
# im.show()
import tkinter as tk
import pygame
pygame.init()
pygame.mixer.music.load("Brenda Lee - Rockin' Around The Christmas Tree (Official Music Video).mp3")
image=Image.open('christmas.jpg')
image.show()
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

