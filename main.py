import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
import matplotlib.pyplot as plt
import numpy as np
import os

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Detector de Impedimento")

        self.btn = tk.Button(root, text="Carregar imagem", command=self.carregar_imagem)
        self.btn.pack()

        self.label = tk.Label(root)
        self.label.pack()
        self.canny_label = tk.Label(root)
        self.canny_label.pack()

        self.img_path = None

    def carregar_imagem(self):
        initial_dir = os.path.join(os.path.dirname(__file__), "images")
        file_path = filedialog.askopenfilename(
            initialdir=initial_dir,
            filetypes=[("images", "*.png;*.jpg;*.jpeg")]
        )
        if file_path:
            self.img_path = file_path
            
            cv_img = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
            assert cv_img is not None, "file could not be read, check with os.path.exists()"
            pil_img = Image.fromarray(cv_img)
            altura, largura = cv_img.shape[:2]
            if (altura * 9) / 16 == largura:
                altura = altura//4
                largura = largura//4
            else:
                altura, largura = 700, 393
            pil_img = pil_img.resize((altura, largura))
            img_tk = ImageTk.PhotoImage(pil_img)
            self.label.config(image=img_tk)
            self.label.image = img_tk  
            
            edges = cv2.Canny(cv_img,50,250)
            pil_edges = Image.fromarray(edges)
            pil_edges = pil_edges.resize((altura, largura))
            img_edges_tk = ImageTk.PhotoImage(pil_edges)
            self.canny_label.config(image=img_edges_tk)
            self.canny_label.image = img_edges_tk  
            
            

           

root = tk.Tk()
root.geometry("1920x1080")
root.resizable(False, False)

app = App(root)
root.mainloop()