import tkinter as tk
window=tk.Tk()
window.geometry= ('500x400')
button1=tk.Button( text= 'Song 1')
window.mainloop()
from PIL import Image
import pygame
pygame.init()
 
pygame.mixer.music.pause()
pygame.mixer.music.load("Brenda Lee - Rockin' Around The Christmas Tree (Official Music Video).mp3")
image=Image.open('christmas.jpg')
image.show()
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
pygame.mixer.music.load("The Kid LAROI - NIGHTS LIKE THIS (Lyrics).mp3")
image2=Image.open("nights.jpg")
image2.show()
pygame.mixer.music.load()