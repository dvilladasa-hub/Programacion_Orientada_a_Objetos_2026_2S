import io
import os
import tkinter as ñ
from tkinter import messagebox
class LeerArchivo:
    @staticmethod
    def crear_archivo_prueba():
        if not os.path.exists("prueba.txt"):
            with open("prueba.txt", "w", encoding="utf-8") as f:
                for i in range(1, 11):
                    f.write(f"Linea {i}\n")
    @staticmethod
    def leer_contenido(nombre_archivo):
        archivo = open(nombre_archivo, "rb")
        buffer = io.BufferedReader(archivo)
        conversor = io.TextIOWrapper(buffer, encoding="utf-8")
        lineas = []
        linea = conversor.readline()
        while linea != "":
            lineas.append(linea.rstrip("\n"))
            linea = conversor.readline()
        conversor.close()
        return "\n".join(lineas)
    @staticmethod
    def leer_en_mayusculas(nombre_archivo):
        contenido = LeerArchivo.leer_contenido(nombre_archivo)
        return contenido.upper()
class Ventana:
    def Gui(self):
        LeerArchivo.crear_archivo_prueba()
        t = ñ.Tk()
        t.title("Ejercicio 6.8. Lectura de Archivos")
        t.geometry("460x480")
        t.config(bg="#D0EEFD")
        ñ.Label(t, text="Nombre del archivo (.txt)", fg="black", bg="white", font=("Arial", 13, "bold")).pack(pady=10)
        self.v_arch = ñ.Entry(t, font=("Arial", 12), width=30)
        self.v_arch.insert(0, "prueba.txt")
        self.v_arch.pack(pady=5)
        ñ.Button(t, text="Leer Archivo", command=self.mostrar_normal, font=("Arial", 11, "bold")).pack(pady=5)
        ñ.Button(t, text="Leer en Mayúsculas", command=self.mostrar_mayusculas, font=("Arial", 11, "bold")).pack(pady=5)
        self.caja_texto = ñ.Text(t, height=13, width=45, font=("Arial", 11))
        self.caja_texto.pack(pady=10)
        t.mainloop()
    def mostrar_normal(self):
        try:
            nombre = self.v_arch.get().strip()
            if nombre == "":
                raise FileNotFoundError
            texto = LeerArchivo.leer_contenido(nombre)
            self.caja_texto.delete("1.0", ñ.END)
            self.caja_texto.insert(ñ.END, texto)
        except (FileNotFoundError, IOError):
            messagebox.showerror("Error", "No se pudo leer el archivo.")
    def mostrar_mayusculas(self):
        try:
            nombre = self.v_arch.get().strip()
            if nombre == "":
                raise FileNotFoundError
            texto = LeerArchivo.leer_en_mayusculas(nombre)
            self.caja_texto.delete("1.0", ñ.END)
            self.caja_texto.insert(ñ.END, texto)
        except (FileNotFoundError, IOError):
            messagebox.showerror("Error", "No se pudo leer el archivo.")
a = Ventana()
a.Gui()