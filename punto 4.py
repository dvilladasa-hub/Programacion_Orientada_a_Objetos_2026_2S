import tkinter as ñ
from tkinter import messagebox
class ErrorValidacion(Exception):
    def __init__(self, mensaje):
        self.mensaje = mensaje
class Programador:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos
class EquipoMaratonProgramacion:
    def __init__(self, nombre_equipo, universidad, lenguaje_programacion):
        self.nombre_equipo = nombre_equipo
        self.universidad = universidad
        self.lenguaje_programacion = lenguaje_programacion
        self.programadores = []
        self.tamano_equipo = 0
    def esta_lleno(self):
        return self.tamano_equipo == 3
    def anadir(self, programador):
        if self.esta_lleno():
            raise ErrorValidacion("El equipo está completo. No se pudo agregar programador.")
        self.programadores.append(programador)
        self.tamano_equipo += 1
    def validar_minimo(self):
        if self.tamano_equipo < 2:
            raise ErrorValidacion("El equipo debe tener mínimo 2 programadores.")
    @staticmethod
    def validar_campo(campo):
        if campo.strip() == "":
            raise ErrorValidacion("El campo no puede estar vacío.")
        for c in campo:
            if c.isdigit():
                raise ErrorValidacion("El nombre no puede tener dígitos.")
        if len(campo) >= 20:
            raise ErrorValidacion("La longitud debe ser inferior a 20 caracteres.")
    @staticmethod
    def validar_contrasena(c1, c2):
        if len(c1) < 8:
            raise ErrorValidacion("La contraseña debe tener mínimo 8 caracteres.")
        if " " in c1:
            raise ErrorValidacion("La contraseña no debe tener espacios en blanco.")
        if not any(c.isalpha() for c in c1):
            raise ErrorValidacion("La contraseña debe tener por lo menos un carácter.")
        if not any(c.isupper() for c in c1):
            raise ErrorValidacion("La contraseña debe tener por lo menos una mayúscula.")
        if not any(c.isdigit() for c in c1):
            raise ErrorValidacion("La contraseña debe tener por lo menos un número.")
        if not any(not c.isalnum() for c in c1):
            raise ErrorValidacion("La contraseña debe tener por lo menos un carácter especial.")
        if c1 != c2:
            raise ErrorValidacion("Las contraseñas ingresadas no coinciden.")
class Ventana:
    def Gui(self):
        t = ñ.Tk()
        t.title("Ejercicio 6.7. Equipo Maratón y Contraseña")
        t.geometry("460x700")
        t.config(bg="#D0EEFD")
        self.equipo = None
        ñ.Label(t, text="Nombre del equipo", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=3)
        self.v_eq = ñ.Entry(t)
        self.v_eq.pack()
        ñ.Label(t, text="Universidad", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=3)
        self.v_uni = ñ.Entry(t)
        self.v_uni.pack()
        ñ.Label(t, text="Lenguaje de programación", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=3)
        self.v_len = ñ.Entry(t)
        self.v_len.pack()
        ñ.Button(t, text="Crear Equipo", command=self.crear_equipo).pack(pady=5)
        ñ.Label(t, text="Nombre integrante", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=3)
        self.v_nom = ñ.Entry(t)
        self.v_nom.pack()
        ñ.Label(t, text="Apellidos integrante", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=3)
        self.v_ape = ñ.Entry(t)
        self.v_ape.pack()
        ñ.Button(t, text="Añadir Programador (Mín 2 - Máx 3)", command=self.agregar_programador).pack(pady=5)
        ñ.Button(t, text="Verificar Equipo (Mín 2 integrantes)", command=self.verificar_equipo).pack(pady=5)
        ñ.Label(t, text="Contraseña (Propuesto)", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=3)
        self.v_c1 = ñ.Entry(t, show="*")
        self.v_c1.pack()
        ñ.Label(t, text="Confirmar contraseña", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=3)
        self.v_c2 = ñ.Entry(t, show="*")
        self.v_c2.pack()
        ñ.Button(t, text="Validar Contraseña", command=self.verificar_clave).pack(pady=5)
        t.mainloop()
    def crear_equipo(self):
        try:
            eq = self.v_eq.get()
            uni = self.v_uni.get()
            leng = self.v_len.get()
            if not eq.strip() or not uni.strip() or not leng.strip():
                raise ErrorValidacion("Todos los datos del equipo son obligatorios.")
            self.equipo = EquipoMaratonProgramacion(eq, uni, leng)
            messagebox.showinfo("Equipo Creado", f"Equipo '{eq}' de {uni} ({leng}) listo para recibir integrantes.")
        except ErrorValidacion as e:
            messagebox.showerror("Error", e.mensaje)
    def agregar_programador(self):
        try:
            if self.equipo is None:
                raise ErrorValidacion("Primero debes crear el equipo.")
            nom = self.v_nom.get()
            ape = self.v_ape.get()
            EquipoMaratonProgramacion.validar_campo(nom)
            EquipoMaratonProgramacion.validar_campo(ape)
            prog = Programador(nom, ape)
            self.equipo.anadir(prog)
            estado = "Equipo completo (3/3)." if self.equipo.esta_lleno() else f"Integrantes actuales: {self.equipo.tamano_equipo}/3 (mínimo 2)."
            messagebox.showinfo("Programador Añadido", f"{nom} {ape} agregado.\n{estado}")
            self.v_nom.delete(0, ñ.END)
            self.v_ape.delete(0, ñ.END)
        except ErrorValidacion as e:
            messagebox.showerror("Error de Validación", e.mensaje)
    def verificar_equipo(self):
        try:
            if self.equipo is None:
                raise ErrorValidacion("Primero debes crear el equipo.")
            self.equipo.validar_minimo()
            lista = "\n".join([f"- {p.nombre} {p.apellidos}" for p in self.equipo.programadores])
            messagebox.showinfo("Equipo Válido", f"Equipo '{self.equipo.nombre_equipo}' confirmado con {self.equipo.tamano_equipo} integrantes:\n{lista}")
        except ErrorValidacion as e:
            messagebox.showerror("Error en el Equipo", e.mensaje)
    def verificar_clave(self):
        try:
            EquipoMaratonProgramacion.validar_contrasena(self.v_c1.get(), self.v_c2.get())
            messagebox.showinfo("Éxito", "Contraseña válida y confirmada correctamente.")
        except ErrorValidacion as e:
            messagebox.showerror("Error de Contraseña", e.mensaje)
a = Ventana()
a.Gui()