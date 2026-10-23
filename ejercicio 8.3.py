import tkinter as tk
from tkinter import messagebox
from math import pi
from pathlib import Path
from PIL import Image, ImageTk
usuario = Path.home()
carpeta_descargas = usuario / "Downloads"
if not carpeta_descargas.exists():
    carpeta_descargas = usuario / "Descargas"
def cargar_imagen(nombre):
    ruta = carpeta_descargas / nombre
    imagen = Image.open(ruta)
    imagen.thumbnail((180, 130))
    return ImageTk.PhotoImage(imagen)
class FiguraGeometrica:
    def __init__(self):
        self.volumen = 0.0
        self.superficie = 0.0
    def setvolumen(self, volumen):
        self.volumen = volumen
    def getvolumen(self):
        return self.volumen
    def setsuperficie(self, superficie):
        self.superficie = superficie
    def getsuperficie(self):
        return self.superficie
class Cilindro(FiguraGeometrica):
    def __init__(self, radio, altura):
        super().__init__()
        self.radio = radio
        self.altura = altura
        self.Cvolumen()
        self.Csuperficie()
    def Cvolumen(self):
        calculo = pi * self.altura * self.radio**2
        self.setvolumen(calculo)
        return calculo
    def Csuperficie(self):
        calculo = (2 * pi * self.altura * self.radio+ 2 * pi * self.radio**2)
        self.setsuperficie(calculo)
        return calculo
class Esfera(FiguraGeometrica):
    def __init__(self, radio):
        super().__init__()
        self.radio = radio
        self.Cvolumen()
        self.Csuperficie()
    def Cvolumen(self):
        calculo = (4 / 3) * pi * self.radio**3
        self.setvolumen(calculo)
        return calculo
    def Csuperficie(self):
        calculo = 4 * pi * self.radio**2
        self.setsuperficie(calculo)
        return calculo
class Piramide(FiguraGeometrica):
    def __init__(self, base, altura, apotema):
        super().__init__()
        self.base = base
        self.altura = altura
        self.apotema = apotema
        self.Cvolumen()
        self.Csuperficie()
    def Cvolumen(self):
        calculo = (self.base**2 * self.altura) / 3
        self.setvolumen(calculo)
        return calculo
    def Csuperficie(self):
        calculo = self.base**2 + 2 * self.base * self.apotema
        self.setsuperficie(calculo)
        return calculo
class PrismaPentagonal(FiguraGeometrica):
    def __init__(self, lado, apotema, longitud):
        super().__init__()
        self.lado = lado
        self.apotema = apotema
        self.longitud = longitud
        self.Cvolumen()
        self.Csuperficie()
    def Cvolumen(self):
        area_base = (5 * self.lado * self.apotema) / 2
        calculo = area_base * self.longitud
        self.setvolumen(calculo)
        return calculo
    def Csuperficie(self):
        area_base = (5 * self.lado * self.apotema) / 2
        perimetro = 5 * self.lado
        calculo = 2 * area_base + perimetro * self.longitud
        self.setsuperficie(calculo)
        return calculo
class VentanaFigura:
    def __init__(self, ventana, titulo, campos):
        self.ventana = ventana
        self.campos = {}
        ventana.title(titulo)
        ventana.geometry("360x560")
        ventana.resizable(False, False)
        ventana.configure(bg="#EAF4F4")
        tk.Label(ventana,text=titulo,font=("Arial", 16, "bold"),bg="#EAF4F4").pack(pady=12)
        self.imagen = None
        imagenes = {"Cálculo del cilindro": "cilindro.png","Cálculo de la esfera": "esfera.png","Cálculo de la pirámide": "piramide.png","Prisma pentagonal": "prisma pentagonal.png"}
        nombre_imagen = imagenes.get(titulo)
        if nombre_imagen:
            try:
                self.imagen = cargar_imagen(nombre_imagen)
                tk.Label(ventana,image=self.imagen,bg="#EAF4F4").pack(pady=5)
            except FileNotFoundError:
                messagebox.showwarning("Imagen no encontrada",f"No se encontró {nombre_imagen} en Descargas.",parent=ventana)
        for nombre in campos:
            tk.Label(ventana,text=nombre + " (cm):",font=("Arial", 11),bg="#EAF4F4").pack(pady=(5, 0))
            entrada = tk.Entry(ventana, justify="center")
            entrada.pack()
            self.campos[nombre] = entrada
        tk.Button(ventana,text="Calcular",command=self.calcular,bg="#319795",fg="white",font=("Arial", 11, "bold"),width=15).pack(pady=15)
        self.lbl_volumen = tk.Label(ventana,text="Volumen: ",font=("Arial", 11),bg="#EAF4F4")
        self.lbl_volumen.pack(pady=3)
        self.lbl_superficie = tk.Label(ventana,text="Superficie: ",font=("Arial", 11),bg="#EAF4F4")
        self.lbl_superficie.pack(pady=3)
        tk.Button(ventana,text="Limpiar",command=self.limpiar,width=12).pack(pady=10)

    def obtener_datos(self):
        datos = []
        for nombre, entrada in self.campos.items():
            texto = entrada.get().strip()
            if not texto:
                messagebox.showwarning("Dato faltante",f"Debes ingresar: {nombre}.",parent=self.ventana)
                entrada.focus_set()
                return None
            try:
                numero = float(texto.replace(",", "."))
            except ValueError:
                messagebox.showerror("Dato inválido",f"El valor de {nombre} debe ser numérico.",parent=self.ventana)
                entrada.focus_set()
                return None
            if numero <= 0:
                messagebox.showwarning("Valor inválido",f"{nombre} debe ser mayor que cero.",parent=self.ventana)
                entrada.focus_set()
                return None
            datos.append(numero)
        return datos
    def mostrar_resultados(self, figura):
        self.lbl_volumen.config(
            text=f"Volumen: {figura.getvolumen():.2f} cm³")
        self.lbl_superficie.config(text=f"Superficie: {figura.getsuperficie():.2f} cm²")
    def limpiar(self):
        for entrada in self.campos.values():
            entrada.delete(0, tk.END)
        self.lbl_volumen.config(text="Volumen: ")
        self.lbl_superficie.config(text="Superficie: ")
class VentanaCilindro(VentanaFigura):
    def __init__(self, ventana):
        super().__init__(ventana,"Cálculo del cilindro",["Radio", "Altura"])
    def calcular(self):
        datos = self.obtener_datos()
        if datos is None:
            return
        radio, altura = datos
        figura = Cilindro(radio, altura)
        self.mostrar_resultados(figura)
class VentanaEsfera(VentanaFigura):
    def __init__(self, ventana):
        super().__init__(ventana,"Cálculo de la esfera",["Radio"])
    def calcular(self):
        datos = self.obtener_datos()
        if datos is None:
            return
        radio = datos[0]
        figura = Esfera(radio)
        self.mostrar_resultados(figura)
class VentanaPiramide(VentanaFigura):
    def __init__(self, ventana):
        super().__init__(ventana,"Cálculo de la pirámide",["Base (lado)", "Altura", "Apotema"])
    def calcular(self):
        datos = self.obtener_datos()
        if datos is None:
            return
        base, altura, apotema = datos
        figura = Piramide(base, altura, apotema)
        self.mostrar_resultados(figura)
class VentanaPrismaPentagonal(VentanaFigura):
    def __init__(self, ventana):
        super().__init__(ventana,"Prisma pentagonal",["Lado del pentágono", "Apotema", "Longitud"])
    def calcular(self):
        datos = self.obtener_datos()
        if datos is None:
            return
        lado, apotema, longitud = datos
        figura = PrismaPentagonal(lado, apotema, longitud)
        self.mostrar_resultados(figura)
class VentanaPrincipal:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana_prisma = None
        ventana.title("Figuras geométricas")
        ventana.geometry("360x390")
        ventana.resizable(False, False)
        ventana.configure(bg="#D8F7F7")
        tk.Label(ventana, text="FIGURAS GEOMÉTRICAS",font=("Arial", 16, "bold"),bg="#D8F7F7").pack(pady=20)
        tk.Label(ventana,text="Selecciona una figura:",font=("Arial", 12),bg="#D8F7F7").pack(pady=5)
        tk.Button(ventana,text="Cilindro",command=self.abrir_cilindro,width=20,bg="#319795",fg="white").pack(pady=7)
        tk.Button(ventana,text="Esfera",command=self.abrir_esfera,width=20,bg="#3182CE",fg="white").pack(pady=7)
        tk.Button(ventana,text="Pirámide",command=self.abrir_piramide,width=20,bg="#805AD5",fg="white").pack(pady=7)
        tk.Button(ventana,text="Prisma pentagonal",command=self.abrir_prisma,width=20,bg="#DD6B20",fg="white").pack(pady=7)
        self.ventana_cilindro = None
        self.ventana_esfera = None
        self.ventana_piramide = None
    def abrir_cilindro(self):
        if (self.ventana_cilindro is None
                or not self.ventana_cilindro.winfo_exists()):
            nueva = tk.Toplevel(self.ventana)
            self.ventana_cilindro = nueva
            VentanaCilindro(nueva)
        self.ventana_cilindro.lift()
    def abrir_esfera(self):
        if (self.ventana_esfera is None
                or not self.ventana_esfera.winfo_exists()):
            nueva = tk.Toplevel(self.ventana)
            self.ventana_esfera = nueva
            VentanaEsfera(nueva)
        self.ventana_esfera.lift()
    def abrir_piramide(self):
        if (self.ventana_piramide is None
                or not self.ventana_piramide.winfo_exists()):
            nueva = tk.Toplevel(self.ventana)
            self.ventana_piramide = nueva
            VentanaPiramide(nueva)
        self.ventana_piramide.lift()
    def abrir_prisma(self):
        if (self.ventana_prisma is None
            or not self.ventana_prisma.winfo_exists()):
            nueva = tk.Toplevel(self.ventana)
            self.ventana_prisma = nueva
            VentanaPrismaPentagonal(nueva)
        self.ventana_prisma.lift()
if __name__ == "__main__":
    V = tk.Tk()
    app = VentanaPrincipal(V)
    V.mainloop()