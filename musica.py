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

