# coding: utf-8
import sys
import math
major=sys.version_info.major
minor=sys.version_info.minor
if major==2 and minor==7 :
    import Tkinter as tk
    import tkFileDialog as filedialog
elif major==3 :
    import tkinter as tk
    from tkinter import filedialog
else :
    if __name__ == "__main__" :
        print("Your python version is : ",major,minor)
        print("... I guess it will work !")
    import tkinter as tk
    from tkinter import filedialog 

from math import pi,sin,radians
from generator import Generator
from screen import Screen
import json 
from tkinter import messagebox
from PIL import ImageGrab

        
class Controller :
    def __init__(self,view,model):
        self.view=view
        self.model=model
        self.gui()
        self.view.screen.bind("<Configure>",self.resize)
        self.actions_binding()
        #Menubar(self.view.parent,self.model)
   
    def gui(self) :
        #print("Controller.gui()")
        self.frame=tk.LabelFrame(self.view.parent,text=self.model.get_name())
        self.var_mag=tk.IntVar()
        self.var_mag.set(1)
        self.varF_mag=tk.IntVar()
        self.varF_mag.set(1)
        self.varP_mag=tk.IntVar()
        self.varP_mag.set(0)
        self.varH_mag=tk.IntVar()
        self.varH_mag.set(1)
    

        self.radio_pair = tk.StringVar()
        self.radio_pair.set("Pair")

        self.radio_btn1 = tk.Radiobutton(self.frame, text="Pair", variable=self.radio_pair, value="Pair")
        self.radio_btn2 = tk.Radiobutton(self.frame, text="Impair", variable=self.radio_pair, value="Impair")
        self.radio_btn3 = tk.Radiobutton(self.frame, text="All", variable=self.radio_pair, value="All")

        self.check_sig = tk.IntVar()
        self.check_sig.set(1)
        self.check_signal = tk.Checkbutton(self.frame, text="Signal", variable=self.check_sig)
        self.check_spo = tk.IntVar()
        self.check_spo.set(0)
        self.check_spot = tk.Checkbutton(self.frame, text="Spot", variable=self.check_spo)


        self.scaleA=tk.Scale(self.frame,variable=self.var_mag,
                             label="Amplitude",
                             orient="horizontal",length=250,
                             from_=0,to=5,tickinterval=1)
        self.scaleF=tk.Scale(self.frame,variable=self.varF_mag,
                             label="Frequence",
                             orient="horizontal",length=250,
                             from_=0,to=5,tickinterval=1)
        self.scaleP=tk.Scale(self.frame,variable=self.varP_mag,
                             label="Phase",
                             orient="horizontal",length=250,
                             from_=-10,to=10,tickinterval=1)
        self.scaleH=tk.Scale(self.frame,variable=self.varH_mag,
                             label="Harmonic",
                             orient="horizontal",length=250,
                             from_=0,to=5,tickinterval=1)
        self.barre_menu = tk.Menu(self.view.parent)
        self.view.parent.config(menu=self.barre_menu)

        # Menu "Fichier"
        menu_fichier = tk.Menu(self.barre_menu, tearoff=0)
        menu_fichier.add_command(label="Open", command=self.Open)
        menu_fichier.add_command(label="Save", command=self.save)
        menu_fichier.add_separator()
        menu_fichier.add_command(label="Save Image", command=self.SaveImage)
        self.barre_menu.add_cascade(label="File", menu=menu_fichier)

        # Menu "Help"
        menu_help = tk.Menu(self.barre_menu, tearoff=0)
        menu_help.add_command(label="About Us", command=self.about_us)
        menu_help.add_command(label="About Tkinter", command=self.about_tkinter)
        menu_help.add_command(label="About Python", command=self.about_python)
        self.barre_menu.add_cascade(label="Help", menu=menu_help)


    def about_us(self):
        messagebox.showinfo("About Us", "Ceci est une application de démonstration.\nAuteur: Vous")

    def about_tkinter(self):
        messagebox.showinfo("About Tkinter", "Tkinter est une bibliothèque graphique pour Python.")

    def about_python(self):
        messagebox.showinfo("About Python", "Python est un langage de programmation interprété et polyvalent.")

    def Open(self):
        formats = [ ('.json',"*.json")]

         # Demander à l'utilisateur de choisir un nom de fichier et un format
        filename = filedialog.askopenfilename(parent=self.view.parent, filetypes=formats, title="Save...")

        if len(filename) > 0:
            with open(filename, 'r') as fichier:
                        donnees = json.load(fichier)
                        self.model.name=donnees["nom"]
                        self.model.m=donnees["amplitude"]
                        self.model.f=donnees["frequence"]
                        self.model.p=donnees["phase"]
                        self.model.harmonics=donnees["harmonics"]
                        self.model.pair=donnees["paire"]
                        self.model.signal=donnees["signale"]
                        self.model.sig=donnees["sig"]
                        self.model.units=donnees["unites"]
                        self.model.samples=donnees["samples"]
                        self.model.generate()
                        print("harmonics",self.model.harmonics)
                        self.varH_mag.set(self.model.harmonics)
                        self.var_mag.set(self.model.m)
                       
                        self.varF_mag.set(self.model.f)
                     
                        self.varP_mag.set(self.model.p)
                        self.check_sig.set(self.model.sig)
                        self.radio_pair.set(self.model.pair)
                    
                      


       


    def SaveImage(self):
        formats = [ ('png',"*.png")]

         # Demander à l'utilisateur de choisir un nom de fichier et un format
        filename = filedialog.asksaveasfilename(parent=self.view.parent, filetypes=formats, title="Save...")
        x = self.view.parent.winfo_rootx()
        y = self.view.parent.winfo_rooty()
        width = self.view.parent.winfo_width()
        height = self.view.parent.winfo_width()
        print("width=",width,"height=",height,"x=",x,"y=",y)
        screenshot = ImageGrab.grab(bbox=(x, y, x + width, y + height))

        # Enregistrement de l'image
        screenshot.save(filename+".png")
        print("Capture d'écran enregistrée avec succès!")

    def save(self):
        #l'underscore (_) est souvent utilisé comme nom de variable temporaire lorsqu'on n'a pas l'intention d'utiliser la valeur de cette variable.
        formats = [ ('.json',"*.json")]

         # Demander à l'utilisateur de choisir un nom de fichier et un format
        filename = filedialog.asksaveasfilename(parent=self.view.parent, filetypes=formats, title="Save...")
        print("filename",filename)
        if len(filename) > 0:
            
             #filename.split('.', 1)
             # Exemple de données
             donnees = {
                 "nom": self.model.name,
                 "amplitude": self.model.m,
                 "frequence":self.model.f,
                 "phase":self.model.p,
                 "harmonics":self.model.harmonics,
                 "samples": self.model.samples,
                 "unites":self.model.units,
                 "paire": self.model.pair,
                 "sig": self.model.sig,
                 "signale":self.model.signal
       
             }
             filename+=".json"
             # Sauvegarder les données dans le fichier approprié en fonction de l'extension
             with open(filename, 'w') as fichier:
                     json.dump(donnees, fichier,indent=4)
                     print("Les données ont été sauvegardées dans {filename}.")
           

    def close_app(self):
        exit()
        



    def actions_binding(self) :
        #print("Controller.actions_binding()")
        self.scaleA.bind("<B1-Motion>",self.on_magnitude_action)
        self.scaleF.bind("<B1-Motion>",self.on_frequency_action)
        self.scaleP.bind("<B1-Motion>",self.on_phase_action)
        self.scaleH.bind("<B1-Motion>",self.on_harmonic_action)
        self.radio_btn1.bind("<ButtonRelease-1>",self.on_paire_action)
        self.radio_btn2.bind("<ButtonRelease-1>",self.on_paire_action)
        self.radio_btn3.bind("<ButtonRelease-1>",self.on_paire_action)
        self.check_signal.bind("<ButtonRelease-1>",self.on_check_signal_action)
        self.check_spot.bind("<ButtonRelease-1>",self.on_check_spot_action)
    # callbacks (on_<name>_action(...) )
    def on_magnitude_action(self,event):
        #print("Controller.on_magnitude_action()")
        if  self.model.m != self.var_mag.get() :
            self.model.m =self.var_mag.get()
            self.model.generate()

    def on_frequency_action(self,event):
        if  self.model.f != self.varF_mag.get() :
            self.model.f =self.varF_mag.get()
            self.model.generate()

    def on_phase_action(self,event):
        if  self.model.p != self.varP_mag.get() :
            self.model.p =self.varP_mag.get()
            self.model.generate()


    def on_harmonic_action(self,event):
        
        if  self.model.harmonics != self.varH_mag.get() :
            self.model.harmonics =self.varH_mag.get()
            self.model.generate()
        
    def on_paire_action(self,event):    
        if  self.model.pair != self.radio_pair.get() :
            self.model.pair =self.radio_pair.get()
            self.model.generate()
    
    def on_check_signal_action(self,event):
        if   self.check_sig.get()==0 :
            self.view.clear_signal(self.model.get_name())
        if   self.check_sig.get()==1 :
            self.model.generate()
            

    def on_check_spot_action(self,event):    
        if  self.model.pair != self.radio_pair.get() :
            self.model.pair =self.radio_pair.get()
            self.model.generate()
           
    def resize(self,event):
        print("Controller.resize()")
        self.view.width,self.view.height=event.width,event.height
        print("width,height",self.view.width,self.view.height)
        if self.view.screen.find_withtag("grid"):
            print("grid")
            self.view.screen.delete("grid")
        self.view.create_grid(self.view.units)
        self.view.update(self.model)
        # TO DO  :
        # delete existing grid
        # create grid with new dimension
        # plot signal with new dimension 
        # 
    
    def layout(self) :
        print("Controller.layout()")
        self.frame.pack()
        #self.scaleA.pack()
        self.scaleF.pack()
        #self.scaleP.pack()
        self.scaleH.pack()
        self.radio_btn1.pack(side=tk.LEFT)
        self.radio_btn2.pack(side=tk.LEFT)
        self.radio_btn3.pack(side=tk.LEFT)
        self.check_signal.pack()
        self.check_spot.pack()



if   __name__ == "__main__" :
    root=tk.Tk()
    view=Screen(root)
    model=Generator()
    view.layout()
    view.create_grid(8)
    model.attach(view)
    controller=Controller(view,model)
    controller.layout()
    
   
    model.generate()#generer le signal
    
    signal=model.get_signal
    #print(signal)
    #view.plot_signal(signal)
    #view=.update(model)
    root.mainloop()

