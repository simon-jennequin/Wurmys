"""Point d'entrée de Wurmys (reconstitué à partir du bytecode de main.exe)."""
import os
import sys

# Les images et les sons sont chargés avec des chemins relatifs ("data/...").
# Dans l'exe unique, PyInstaller les extrait dans sys._MEIPASS ; sinon ils sont à côté de main.py.
os.chdir(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))))

import pygame

from data.menu import menu
from data.gameplay import gameplay
from data.option import Option
from data.fonction import *

pygame.init()

w, h = pygame.display.Info().current_w, pygame.display.Info().current_h
pygame.display.set_caption("Wurmys: The battle of worms")
logo = pygame.image.load("data/ui/logo.png")
pygame.display.set_icon(logo)
screen = pygame.display.set_mode((w, h), pygame.RESIZABLE)
mode = 1
option = Option()
play_music("data/sound/theme.mp3", option)
while mode != 0:
    if mode == 1:
        mode = menu(option)
    if mode == 10:
        mode = gameplay(option)
        play_music("data/sound/theme.mp3", option)

pygame.quit()
