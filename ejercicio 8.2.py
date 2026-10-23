import tkinter as ñ
from tkinter import messagebox
import statistics
class Notas():
    def __init__(self, lista):
        self.lista = lista
    def Promedio(self):
        return statistics.mean(self.lista)
    def Desviacion(self):
        return statistics.pstdev(self.lista)
    def Nmayor(self):
        return max(self.lista)
    def Nmenor(self):
        return min(self.lista)
def calcular():
    lista_numeros = []
    for i, entrada in enumerate(bd):
        texto = entrada.get().strip()
        if texto == "":
            messagebox.showwarning("Nota faltante",f"Debes ingresar la nota {i + 1}.")
            entrada.focus_set()
            return
        try:
            numero = float(texto.replace(",", "."))
        except ValueError:
            messagebox.showerror("Dato inválido",f"La nota {i + 1} debe ser un número.")
            entrada.focus_set()
            return
        lista_numeros.append(numero)
    mis_notas = Notas(lista_numeros)
    lbl_promedio.config(text=f"Promedio: {mis_notas.Promedio():.2f}")
    lbl_desviacion.config(text=f"Desviación: {mis_notas.Desviacion():.2f}")
    lbl_mayor.config(text=f"Nota Mayor: {mis_notas.Nmayor():.2f}")
    lbl_menor.config(text=f"Nota Menor: {mis_notas.Nmenor():.2f}")
def limpiar():
    for entrada in bd:
        entrada.delete(0, ñ.END)
    lbl_promedio.config(text="Promedio: ")
    lbl_desviacion.config(text="Desviación: ")
    lbl_mayor.config(text="Nota Mayor: ")
    lbl_menor.config(text="Nota Menor: ")
    bd[0].focus_set()
bd = []
V = ñ.Tk()
V.title("Calculadora de Notas")
V.config(bg="#D8F7F7")
V.geometry("300x520")
V.resizable(False, False)
for i in range(5):
    etiqueta = ñ.Label(V,text=f"Nota {i + 1}",font=("Comic Sans MS", 12),bg="#D8F7F7")
    etiqueta.pack()
    entrada = ñ.Entry(V, justify="center")
    entrada.pack(pady=2)
    bd.append(entrada)
btn_calcular = ñ.Button(V,text="Calcular",command=calcular,font=("Comic Sans MS", 11, "bold"),bg="#4CAF50",fg="white")
btn_calcular.pack(pady=10)
btn_limpiar = ñ.Button(V,text="Limpiar",command=limpiar,font=("Comic Sans MS", 11),bg="#f44336",fg="white")
btn_limpiar.pack(pady=5)
lbl_promedio = ñ.Label(V, text="Promedio: ",font=("Comic Sans MS", 11), bg="#D8F7F7")
lbl_promedio.pack()
lbl_desviacion = ñ.Label(V, text="Desviación: ",font=("Comic Sans MS", 11), bg="#D8F7F7")
lbl_desviacion.pack()
lbl_mayor = ñ.Label(V, text="Nota Mayor: ",font=("Comic Sans MS", 11), bg="#D8F7F7")
lbl_mayor.pack()
lbl_menor = ñ.Label(V, text="Nota Menor: ",font=("Comic Sans MS", 11), bg="#D8F7F7")
lbl_menor.pack()
V.mainloop()