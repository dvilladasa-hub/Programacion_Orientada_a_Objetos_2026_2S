import os
import tkinter as ñ
from tkinter import messagebox, filedialog

class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero, salario_dia, dias_trabajados, otros_ingresos, pagos_salud, aporte_pensiones):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def calcular_nomina(self):
        return (self.dias_trabajados * self.salario_dia) + self.otros_ingresos - self.pagos_salud - self.aporte_pensiones

class ListaEmpleados:
    def __init__(self):
        self.lista = []

    def agregar_empleado(self, empleado):
        self.lista.append(empleado)

    def calcular_total_nomina(self):
        total = 0
        for e in self.lista:
            total += e.calcular_nomina()
        return total

    def convertir_texto(self):
        texto = ""
        for e in self.lista:
            texto += (
                f"Nombre = {e.nombre}\n"
                f"Apellidos = {e.apellidos}\n"
                f"Cargo = {e.cargo}\n"
                f"Género = {e.genero}\n"
                f"Salario = ${e.salario_dia}\n"
                f"Días trabajados = {e.dias_trabajados}\n"
                f"Otros ingresos = ${e.otros_ingresos}\n"
                f"Pagos salud = ${e.pagos_salud}\n"
                f"Aportes pensiones = ${e.aporte_pensiones}\n"
                f"Sueldo mensual = ${e.calcular_nomina():.2f}\n"
                f"---------\n"
            )
        texto += f"Total nómina = ${self.calcular_total_nomina():.2f}"
        return texto

class VentanaPrincipal:
    def Gui(self):
        self.empleados = ListaEmpleados()
        self.t = ñ.Tk()
        self.t.title("Nómina")
        self.t.geometry("320x350")
        self.t.config(bg="#D0EEFD")

        barra_menu = ñ.Menu(self.t)
        menu_opciones = ñ.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(label="Agregar empleado", command=self.abrir_agregar)
        menu_opciones.add_command(label="Calcular nómina", command=self.abrir_nomina)
        menu_opciones.add_command(label="Guardar archivo", command=self.guardar_archivo)
        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.t.config(menu=barra_menu)

        ñ.Label(self.t, text="Sistema de Nómina", fg="black", bg="white", font=("Arial", 14, "bold")).pack(pady=40)
        ñ.Label(self.t, text="Seleccione una opción en Menú", fg="black", bg="#D0EEFD", font=("Arial", 11)).pack(pady=5)

        self.t.mainloop()

    def abrir_agregar(self):
        v = ñ.Toplevel(self.t)
        v.title("Agregar Empleado")
        v.geometry("360x660")
        v.config(bg="#D0EEFD")

        ñ.Label(v, text="Nombre:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_nom = ñ.Entry(v)
        self.v_nom.pack()

        ñ.Label(v, text="Apellidos:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_ape = ñ.Entry(v)
        self.v_ape.pack()

        ñ.Label(v, text="Cargo:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_cargo = ñ.Listbox(v, height=3, exportselection=False)
        for c in ["Directivo", "Estratégico", "Operativo"]:
            self.v_cargo.insert(ñ.END, c)
        self.v_cargo.selection_set(0)
        self.v_cargo.pack()

        ñ.Label(v, text="Género:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_gen = ñ.StringVar(value="Masculino")
        ñ.Radiobutton(v, text="Masculino", variable=self.v_gen, value="Masculino", bg="#D0EEFD").pack()
        ñ.Radiobutton(v, text="Femenino", variable=self.v_gen, value="Femenino", bg="#D0EEFD").pack()

        ñ.Label(v, text="Salario por día:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_sal = ñ.Entry(v)
        self.v_sal.pack()

        ñ.Label(v, text="Días trabajados al mes:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_dias = ñ.Spinbox(v, from_=1, to=31, width=10)
        self.v_dias.pack()

        ñ.Label(v, text="Otros ingresos:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_otros = ñ.Entry(v)
        self.v_otros.pack()

        ñ.Label(v, text="Pagos por salud:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_salud = ñ.Entry(v)
        self.v_salud.pack()

        ñ.Label(v, text="Aportes pensiones:", fg="black", bg="white", font=("Arial", 11, "bold")).pack(pady=3)
        self.v_pension = ñ.Entry(v)
        self.v_pension.pack()

        ñ.Button(v, text="Agregar", command=self.agregar_empleado, font=("Arial", 11, "bold")).pack(pady=6)
        ñ.Button(v, text="Borrar", command=self.limpiar_campos, font=("Arial", 11, "bold")).pack(pady=3)

    def agregar_empleado(self):
        try:
            nombre = self.v_nom.get().strip()
            apellidos = self.v_ape.get().strip()
            if nombre == "" or apellidos == "":
                raise ValueError
            seleccion = self.v_cargo.curselection()
            if not seleccion:
                raise ValueError
            cargo = self.v_cargo.get(seleccion[0])
            genero = self.v_gen.get()
            salario = float(self.v_sal.get())
            dias = int(self.v_dias.get())
            if dias < 1 or dias > 31:
                raise ValueError
            otros = float(self.v_otros.get())
            salud = float(self.v_salud.get())
            pension = float(self.v_pension.get())

            emp = Empleado(nombre, apellidos, cargo, genero, salario, dias, otros, salud, pension)
            self.empleados.agregar_empleado(emp)
            messagebox.showinfo("Mensaje", "El empleado ha sido agregado")
            self.limpiar_campos()
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número")

    def limpiar_campos(self):
        self.v_nom.delete(0, ñ.END)
        self.v_ape.delete(0, ñ.END)
        self.v_sal.delete(0, ñ.END)
        self.v_otros.delete(0, ñ.END)
        self.v_salud.delete(0, ñ.END)
        self.v_pension.delete(0, ñ.END)

    def abrir_nomina(self):
        v = ñ.Toplevel(self.t)
        v.title("Nómina de Empleados")
        v.geometry("420x350")
        v.config(bg="#D0EEFD")

        ñ.Label(v, text="Lista de empleados", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=10)

        marco = ñ.Frame(v, bg="white")
        marco.pack(pady=5)

        encabezados = ["Nombre", "Apellidos", "Sueldo"]
        for col, texto in enumerate(encabezados):
            ñ.Label(marco, text=texto, fg="black", bg="#B3E5FC", font=("Arial", 11, "bold"), width=14, borderwidth=1, relief="solid").grid(row=0, column=col)

        for fila, e in enumerate(self.empleados.lista, start=1):
            ñ.Label(marco, text=e.nombre, bg="white", font=("Arial", 10), width=14, borderwidth=1, relief="solid").grid(row=fila, column=0)
            ñ.Label(marco, text=e.apellidos, bg="white", font=("Arial", 10), width=14, borderwidth=1, relief="solid").grid(row=fila, column=1)
            ñ.Label(marco, text=f"${e.calcular_nomina():.2f}", bg="white", font=("Arial", 10), width=14, borderwidth=1, relief="solid").grid(row=fila, column=2)

        total = self.empleados.calcular_total_nomina()
        ñ.Label(v, text=f"Total nómina mensual = $ {total:.2f}", fg="black", bg="white", font=("Arial", 12, "bold")).pack(pady=15)

    def guardar_archivo(self):
        carpeta = filedialog.askdirectory()
        if carpeta:
            ruta = os.path.join(carpeta, "Nómina.txt")
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(self.empleados.convertir_texto())
            messagebox.showinfo("Mensaje", "El archivo Nómina.txt se ha guardado correctamente")

a = VentanaPrincipal()
a.Gui()