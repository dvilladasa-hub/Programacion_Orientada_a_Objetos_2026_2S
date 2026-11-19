import tkinter as ñ
from tkinter import messagebox
class VentanaExcepciones:
    def Gui(self):
        t = ñ.Tk()
        t.title("Ejercicio 6.4. Excepciones")
        t.geometry("420x350")
        t.config(bg="#D0EEFD")
        ñ.Label(t, text="Demostración de Excepciones", fg="black", bg="white", font=("Arial", 14, "bold")).pack(pady=10)
        ñ.Label(t, text="Ejercicio 1: Índice Fuera de Límite", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        ñ.Button(t, text="Ejecutar Ejercicio 1", command=self.probar_indice, font=("Arial", 11, "bold")).pack(pady=5)
        ñ.Label(t, text="Ejercicio 2: Formato de Número", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        ñ.Button(t, text="Ejecutar Ejercicio 2", command=self.probar_formato, font=("Arial", 11, "bold")).pack(pady=5)
        t.mainloop()
    def probar_indice(self):
        try:
            texto = "Programación"
            caracter = texto[14]
            messagebox.showinfo("Resultado", f"Carácter: {caracter}")
        except IndexError:
            messagebox.showerror("Error", "Indice de string por fuera del límite")
    def probar_formato(self):
        try:
            numero = int("Número")
            messagebox.showinfo("Resultado", f"Número: {numero}")
        except ValueError:
            messagebox.showerror("Error", "Excepción de formato de número")
        finally:
            messagebox.showinfo("Bloque finally", "Ingresando al finally")
a = VentanaExcepciones()
a.Gui()