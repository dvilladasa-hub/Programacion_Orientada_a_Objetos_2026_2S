import math
import tkinter as ñ
from tkinter import messagebox
class ErrorAritmetico(Exception):
    def __init__(self, mensaje, valor_erroneo):
        self.mensaje = mensaje
        self.valor_erroneo = valor_erroneo
class CalculosNumericos:
    @staticmethod
    def calcular_logaritmo_neperiano(valor):
        if valor <= 0:
            raise ErrorAritmetico("El valor debe ser positivo para el logaritmo", valor)
        return math.log(valor)
    @staticmethod
    def calcular_raiz_cuadrada(valor):
        if valor < 0:
            raise ErrorAritmetico("El valor debe ser positivo para la raíz cuadrada", valor)
        return math.sqrt(valor)
    @staticmethod
    def calcular_pendiente(x1, y1, x2, y2):
        if x2 - x1 == 0:
            raise ErrorAritmetico("División por cero: la recta es vertical (x1 = x2)", x2 - x1)
        return (y2 - y1) / (x2 - x1)
    @staticmethod
    def calcular_punto_medio(x1, y1, x2, y2):
        return ((x1 + x2) / 2, (y1 + y2) / 2)
    @staticmethod
    def calcular_raices_cuadratica(a, b, c):
        if a == 0:
            raise ErrorAritmetico("El coeficiente 'a' no puede ser cero en una ecuación cuadrática", a)
        discriminante = (b ** 2) - (4 * a * c)
        if discriminante < 0:
            raise ErrorAritmetico("Discriminante negativo: la ecuación no tiene raíces reales", discriminante)
        x1 = (-b + math.sqrt(discriminante)) / (2 * a)
        x2 = (-b - math.sqrt(discriminante)) / (2 * a)
        return (x1, x2)
    @staticmethod
    def convertir_base(numero, base):
        if base < 2 or base > 36:
            raise ErrorAritmetico("La base debe estar entre 2 y 36", base)
        if numero < 0:
            raise ErrorAritmetico("El número entero a convertir debe ser no negativo", numero)
        if numero == 0:
            return "0"
        digitos = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        resultado = ""
        n = numero
        while n > 0:
            resultado = digitos[n % base] + resultado
            n //= base
        return resultado
class Ventana:
    def Gui(self):
        t = ñ.Tk()
        t.title("Ejercicio 6.6. Cálculos Numéricos y Propuestos")
        t.geometry("460x680")
        t.config(bg="#D0EEFD")
        ñ.Label(t, text="1. Logaritmo y Raíz (valor)", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=4)
        self.v_num = ñ.Entry(t)
        self.v_num.pack()
        ñ.Button(t, text="Calcular Log y Raíz", command=self.ejecutar_log_raiz).pack(pady=4)
        ñ.Label(t, text="2. Recta: x1, y1, x2, y2 (separados por coma)", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=4)
        self.v_recta = ñ.Entry(t)
        self.v_recta.pack()
        ñ.Button(t, text="Calcular Pendiente y Punto Medio", command=self.ejecutar_recta).pack(pady=4)
        ñ.Label(t, text="3. Cuadrática: a, b, c (separados por coma)", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=4)
        self.v_cuad = ñ.Entry(t)
        self.v_cuad.pack()
        ñ.Button(t, text="Calcular Raíces", command=self.ejecutar_cuadratica).pack(pady=4)
        ñ.Label(t, text="4. Conversión: numero_base10, base_b", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=4)
        self.v_base = ñ.Entry(t)
        self.v_base.pack()
        ñ.Button(t, text="Convertir Base", command=self.ejecutar_base).pack(pady=4)
        t.mainloop()
    def ejecutar_log_raiz(self):
        try:
            valor = float(self.v_num.get())
            res = []
            try:
                res.append(f"Logaritmo neperiano = {CalculosNumericos.calcular_logaritmo_neperiano(valor):.4f}")
            except ErrorAritmetico as e:
                res.append(f"Error Logaritmo: {e.mensaje} ({e.valor_erroneo})")
            try:
                res.append(f"Raíz cuadrada = {CalculosNumericos.calcular_raiz_cuadrada(valor):.4f}")
            except ErrorAritmetico as e:
                res.append(f"Error Raíz: {e.mensaje} ({e.valor_erroneo})")
            messagebox.showinfo("Logaritmo y Raíz", "\n".join(res))
        except ValueError:
            messagebox.showerror("Error", "Ingresa un valor numérico válido.")
    def ejecutar_recta(self):
        try:
            datos = [float(x.strip()) for x in self.v_recta.get().split(",")]
            if len(datos) != 4:
                raise ValueError
            xm, ym = CalculosNumericos.calcular_punto_medio(*datos)
            try:
                m = CalculosNumericos.calcular_pendiente(*datos)
                txt_m = f"Pendiente = {m:.4f}"
            except ErrorAritmetico as e:
                txt_m = f"Error Pendiente: {e.mensaje}"
            messagebox.showinfo("Recta", f"{txt_m}\nPunto medio = ({xm:.2f}, {ym:.2f})")
        except ValueError:
            messagebox.showerror("Error", "Ingresa exactamente 4 números separados por coma (ej: 1,2,4,6).")
    def ejecutar_cuadratica(self):
        try:
            datos = [float(x.strip()) for x in self.v_cuad.get().split(",")]
            if len(datos) != 3:
                raise ValueError
            x1, x2 = CalculosNumericos.calcular_raices_cuadratica(*datos)
            messagebox.showinfo("Raíces Cuadráticas", f"x1 = {x1:.4f}\nx2 = {x2:.4f}")
        except ErrorAritmetico as e:
            messagebox.showerror("Error Matemático", f"{e.mensaje} (Valor: {e.valor_erroneo})")
        except ValueError:
            messagebox.showerror("Error", "Ingresa exactamente 3 números separados por coma (ej: 1,-3,2).")
    def ejecutar_base(self):
        try:
            datos = [int(x.strip()) for x in self.v_base.get().split(",")]
            if len(datos) != 2:
                raise ValueError
            conv = CalculosNumericos.convertir_base(datos[0], datos[1])
            messagebox.showinfo("Conversión de Base", f"({datos[0]}) en base {datos[1]} = {conv}")
        except ErrorAritmetico as e:
            messagebox.showerror("Error de Conversión", f"{e.mensaje} (Valor: {e.valor_erroneo})")
        except ValueError:
            messagebox.showerror("Error", "Ingresa 2 enteros separados por coma (ej: 45,2).")
a = Ventana()
a.Gui()