# -*- mode: python ; coding: utf-8 -*-
# Produit un seul fichier Wurmys.exe contenant le code, Python, pygame et les ressources.
import os

# Fichiers presents dans data/ mais jamais charges par le jeu
INUTILES = {"game_theme.mp3"}
EXTENSIONS = {".png", ".jpg", ".mp3"}

datas = []
for dossier in ("alpha", "bg", "images", "objet", "skin", "sound", "ui"):
    source = os.path.join(SPECPATH, "data", dossier)
    for nom in os.listdir(source):
        if os.path.splitext(nom)[1].lower() in EXTENSIONS and nom not in INUTILES:
            datas.append((os.path.join(source, nom), "data/" + dossier))

a = Analysis(
    [os.path.join(SPECPATH, "main.py")],
    pathex=[SPECPATH],
    datas=datas,
    excludes=["numpy", "tkinter"],
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="Wurmys",
    upx=False,
    console=False,
)
