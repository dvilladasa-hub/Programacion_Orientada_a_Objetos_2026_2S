import tkinter as ñ
from tkinter import messagebox
class ErrorDeVendedor(Exception):
    def __init__(self, mensaje, valor_erroneo):
        self.mensaje = mensaje
        self.valor_erroneo = valor_erroneo
class Vendedor:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = 0
    def verificar_edad(self, edad):
        if edad < 18:
            raise ErrorDeVendedor("El vendedor debe ser mayor de 18 años.", edad)
        if 0 <= edad <= 120:
            self.edad = edad
        else:
            raise ErrorDeVendedor("La edad no puede ser negativa ni mayor a 120.", edad)
    def imprimir(self):
        return (f"Nombre del vendedor = {self.nombre}\n"
                f"Apellidos del vendedor = {self.apellidos}\n"
                f"Edad del vendedor = {self.edad}")
class Ventana:
    def Gui(self):
        t = ñ.Tk()
        t.title("Ejercicio 6.5. Lanzamiento de excepciones")
        t.geometry("420x400")
        t.config(bg="#D0EEFD")
        text = ñ.Label(t, text="Nombre", fg="black", bg="white", font=("Arial", 15, "bold"))
        text.pack(pady=5)
        self.v1 = ñ.Entry(t)
        self.v1.pack()
        text1 = ñ.Label(t, text="Apellido", fg="black", bg="white", font=("Arial", 15, "bold"))
        text1.pack(pady=5)
        self.v = ñ.Entry(t)
        self.v.pack()
        text2 = ñ.Label(t, text="Edad", fg="black", bg="white", font=("Arial", 15, "bold"))
        text2.pack(pady=5)
        self.v2 = ñ.Entry(t)
        self.v2.pack()
        boton = ñ.Button(t, text="verificar datos", command=self.validar)
        boton.pack(pady=15)
        t.mainloop()
    def validar(self):
        try:
            nombre = self.v1.get()
            apellidos = self.v.get()
            edad = int(self.v2.get())
            vendedor = Vendedor(nombre, apellidos)
            vendedor.verificar_edad(edad)
            messagebox.showinfo("Vendedor Válido", vendedor.imprimir())
        except ErrorDeVendedor as e:
            messagebox.showerror("Error de Vendedor", f"{e.mensaje}\nValor ingresado: {e.valor_erroneo}")
        except ValueError:
            messagebox.showerror("Error de formato", "La edad debe ser un número entero.")
a = Ventana()
a.Gui()

