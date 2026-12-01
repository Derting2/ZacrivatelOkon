import tkinter as tk
import random
import pathlib
from PIL import Image, ImageTk
import threading
import pygame

pygame.mixer.init()

folder = pathlib.Path("Photos")
folder_music = pathlib.Path("SFX")

pictures = [str(file) for file in folder.iterdir() if file.suffix in ('.jpg', '.png')]
sounds = [str(file) for file in folder_music.iterdir() if file.suffix in ('.wav', '.mp3')]

windowopen = 0

root = tk.Tk()
root.title("Закрыватель окон")

screenx = 500
screeny = 400

desktopx, desktopy = root.wm_maxsize()

def minusscore(win_to_destroy):
    sounder = random.randint(0, len(sounds)-1)
    
    mysound = pygame.mixer.Sound(sounds[sounder])
    mysound.set_volume(0.25)
    mysound.play()
    global windowopen
    windowopen -= 1
    print(f"Осталось окон: {windowopen}")
    win_to_destroy.destroy()

    if windowopen == 0:
        root.deiconify()

def startgame():
    global windowopen
    count = scale.get()
    windowopen = count

    root.withdraw()

    for i in range(1, count + 1):

        picture = random.randint(0, len(pictures)-1)
        
        new_win = tk.Toplevel(root)
        new_win.title(f"Mem {i}")
        
        winx = 400
        winy = 400

        maxx = desktopx - winx
        maxy = desktopy - winy

        randomx = random.randint(1, maxx)
        randomy = random.randint(1, maxy)

        new_win.attributes("-toolwindow", True)
        new_win.geometry(f"{winx}x{winy}+{randomx}+{randomy}")
        new_win.resizable(False, False)
        new_win.protocol("WM_DELETE_WINDOW", lambda w=new_win: minusscore(w))

        img = Image.open(f"{pictures[picture]}")

        img_resized = img.resize((winx, winy), Image.Resampling.LANCZOS)

        photo = ImageTk.PhotoImage(img_resized)
        
        label = tk.Label(new_win)
        label.config(image=photo)
        label.image = photo
        
        label.pack()


posx = (desktopx - screenx) // 2
posy = (desktopy - screeny) // 2

root.overrideredirect(True)

root.geometry(f"{screenx}x{screeny}+{posx}+{posy - 20}")

name = tk.Label(root, text="Закрыватель окон", font=("Consolas", 26))
name.pack(pady=(20, 0))

info = tk.Label(root, text="Выберите кол-во окон", font=("Consolas", 20))
info.pack(pady=(100,0))

scale = tk.Scale(root, from_=1, to=250, orient=tk.HORIZONTAL, length=300)
scale.pack(pady=(0, 0))

playbutton = tk.Button(root, text="Начать игру", font=("Consolas",14), command=startgame)
playbutton.pack(pady=(25, 0))

exit_btn = tk.Button(root, text="Закрыть игру", command=root.destroy)
exit_btn.pack(pady=(10,0))

root.mainloop()
