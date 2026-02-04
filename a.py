import tkinter as tk
from PIL import ImageGrab

def save_screenshot():
    # Capture d'écran de la fenêtre principale
    x = root.winfo_rootx()
    y = root.winfo_rooty()
    width = root.winfo_width()
    height = root.winfo_height()
    screenshot = ImageGrab.grab(bbox=(x, y, x + width, y + height))

    # Enregistrement de l'image
    screenshot.save("screenshot.png")
    print("Capture d'écran enregistrée avec succès!")

# Création de la fenêtre Tkinter
root = tk.Tk()
root.title("Capture d'écran")

# Création d'un bouton pour capturer et enregistrer la capture d'écran
button = tk.Button(root, text="Capture d'écran", command=save_screenshot)
button.pack(pady=20)

# Démarrage de la boucle principale de Tkinter
root.mainloop()
