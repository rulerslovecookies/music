import tkinter as tk
window=tk.Tk()
window.geometry("850x300")

button1 = tk.Button(window, text="Brenda Lee - Rockin' Around The Christmas Tree (Official Music Video).mp3", command=Music_1)
button1.pack(side="left")
button2 = tk.Button(window, text="The Kid LAROI - NIGHTS LIKE THIS (Lyrics).mp3", command=Music_2)
button2.pack(side="left")
button3 = tk.Button(window, text="All I Want For Christmas Is You", command=Music_3)
button3.pack(side="left")
button4 = tk.Button(window, text="Jingle Bell Rock", command=Music_4)
button4.pack(side="left")
button5 = tk.Button(window, text="Santa Claus Is Coming To Town", command=Music_5)
button5.pack(side="left")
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
window.geometry("850x300")

