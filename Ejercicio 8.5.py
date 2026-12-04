from datetime import datetime
class Huesped:
    def __init__(self, nom, ape, doc, f_in):
        self.nom=nom
        self.ape=ape
        self.doc=doc
        self.f_in=f_in
        self.f_out=None
    def getNom(self):
        return self.nom
    def setNom(self, nom):
        self.nom=nom
    def getApe(self):
        return self.ape
    def setApe(self, ape):
        self.ape=ape
    def getDoc(self):
        return self.doc
    def setDoc(self, doc):
        self.doc=doc
    def getFechaIngreso(self):
        return self.f_in
    def setFechaIngreso(self, f_in):
        self.f_in=f_in
    def getFechaSalida(self):
        return self.f_out
    def setFechaSalida(self, f_out):
        self.f_out=f_out
    def calcularDias(self):
        return (self.f_out - self.f_in).days
class Habitacion:
    def __init__(self, num, disp, precio):
        self.num=num
        self.disp=disp
        self.precio=precio
        self.huesped=None
    def getNumeroHabitacion(self):
        return self.num
    def setNumeroHabitacion(self, num):
        self.num=num
    def getDisponible(self):
        return self.disp
    def setDisponible(self, disp):
        self.disp=disp
    def getPrecioDia(self):
        return self.precio
    def setPrecioDia(self, precio):
        self.precio=precio
    def getHuesped(self):
        return self.huesped
    def setHuesped(self, huesped):
        self.huesped=huesped
class Hotel:
    def __init__(self):
        self.hab_lista=[]
        for i in range(1, 11):
            p=120000 if i<=5 else 160000
            self.hab_lista.append(Habitacion(i, True, p))
    def buscarHabitacionOcupada(self, num):
        for h in self.hab_lista:
            if h.getNumeroHabitacion()==num and not h.getDisponible():
                return True
        return False
    def buscarFechaIngresoHabitacion(self, num):
        for h in self.hab_lista:
            if h.getNumeroHabitacion()==num and h.getHuesped() is not None:
                return h.getHuesped().getFechaIngreso().strftime("%Y/%m/%d")
        return ""
import tkinter as ñ
from tkinter import messagebox, simpledialog
from datetime import datetime
class VentanaIngreso:
    def __init__(self, t_padre, hotel, num, v_hab):
        self.hotel=hotel
        self.num=num
        self.v_hab=v_hab
        self.v=ñ.Toplevel(t_padre)
        self.v.title("Ingreso")
        self.v.geometry("360x430")
        self.v.config(bg="#D0EEFD")
        self.inicio()
    def inicio(self):
        text=ñ.Label(self.v, text=f"Habitacion: {self.num}")
        text.config(fg="black", bg="#D8F7F7", font=("Arial", 15, "bold"))
        text.pack(pady=4)
        text1=ñ.Label(self.v, text="Fecha ingreso (aaaa-mm-dd)")
        text1.config(fg="black", bg="#D8F7F7", font=("Arial", 14))
        text1.pack(pady=2)
        self.v1=ñ.Entry(self.v, font=("Arial", 14))
        self.v1.pack(pady=2)
        text2=ñ.Label(self.v, text="Nombre")
        text2.config(fg="black", bg="#D8F7F7", font=("Arial", 14))
        text2.pack(pady=2)
        self.v2=ñ.Entry(self.v, font=("Arial", 14))
        self.v2.pack(pady=2)
        text3=ñ.Label(self.v, text="Apellidos")
        text3.config(fg="black", bg="#D8F7F7", font=("Arial", 14))
        text3.pack(pady=2)
        self.v3=ñ.Entry(self.v, font=("Arial", 14))
        self.v3.pack(pady=2)
        text4=ñ.Label(self.v, text="Documento identidad")
        text4.config(fg="black", bg="#D8F7F7", font=("Arial", 14))
        text4.pack(pady=2)
        self.v4=ñ.Entry(self.v, font=("Arial", 14))
        self.v4.pack(pady=2)
        boton=ñ.Button(self.v, text="Aceptar", font=("Arial", 14, "bold"), command=self.registrar)
        boton.pack(pady=6)
        boton1=ñ.Button(self.v, text="Cancelar", font=("Arial", 14), command=self.v.destroy)
        boton1.pack(pady=2)
    def registrar(self):
        f_txt=self.v1.get().strip()
        nom=self.v2.get().strip()
        ape=self.v3.get().strip()
        doc=self.v4.get().strip()
        if not f_txt or not nom or not ape or not doc:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        try:
            f_in=datetime.strptime(f_txt, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "La fecha debe tener formato aaaa-mm-dd")
            return
        for h in self.hotel.hab_lista:
            if h.getNumeroHabitacion()==self.num:
                hu=Huesped(nom, ape, doc, f_in)
                h.setHuesped(hu)
                h.setDisponible(False)
                break
        messagebox.showinfo("Mensaje", "El huesped ha sido registrado")
        self.v.destroy()
        if self.v_hab is not None and self.v_hab.v.winfo_exists():
            self.v_hab.refrescar()
class VentanaHabitaciones:
    def __init__(self, t_padre, hotel):
        self.t_padre=t_padre
        self.hotel=hotel
        self.v=ñ.Toplevel(t_padre)
        self.v.title("Habitaciones")
        self.v.geometry("460x540")
        self.v.config(bg="#D8F7F7")
        self.labels=[]
        self.inicio()
    def inicio(self):
        for h in self.hotel.hab_lista:
            est="Disponible" if h.getDisponible() else "No disponible"
            lbl=ñ.Label(self.v, text=f"Habitacion {h.getNumeroHabitacion()}: {est}")
            lbl.config(fg="black", bg="#D0EEFD", font=("Arial", 14, "bold"))
            lbl.pack(pady=2)
            self.labels.append(lbl)
        text=ñ.Label(self.v, text="Habitacion a ocupar (1-10)")
        text.config(fg="black", bg="#D8F7F7", font=("Arial", 14, "bold"))
        text.pack(pady=4)
        self.v1=ñ.Spinbox(self.v, from_=1, to=10, font=("Arial", 14), width=8)
        self.v1.pack(pady=2)
        boton=ñ.Button(self.v, text="Aceptar", font=("Arial", 14, "bold"), command=self.seleccionar)
        boton.pack(pady=8)
    def refrescar(self):
        for idx, h in enumerate(self.hotel.hab_lista):
            est="Disponible" if h.getDisponible() else "No disponible"
            self.labels[idx].config(text=f"Habitacion {h.getNumeroHabitacion()}: {est}")
    def seleccionar(self):
        try:
            num=int(self.v1.get())
        except ValueError:
            messagebox.showerror("Error", "Numero de habitacion invalido")
            return
        if num<1 or num>10:
            messagebox.showerror("Error", "El numero debe estar entre 1 y 10")
            return
        if self.hotel.buscarHabitacionOcupada(num):
            messagebox.showerror("Error", "La habitacion esta ocupada")
            return
        VentanaIngreso(self.t_padre, self.hotel, num, self)
class VentanaSalida:
    def __init__(self, t_padre, hotel, num):
        self.hotel=hotel
        self.num=num
        self.hab=None
        for h in self.hotel.hab_lista:
            if h.getNumeroHabitacion()==num:
                self.hab=h
                break
        self.v=ñ.Toplevel(t_padre)
        self.v.title("Salida huespedes")
        self.v.geometry("380x420")
        self.v.config(bg="#D0EEFD")
        self.inicio()
    def inicio(self):
        text=ñ.Label(self.v, text=f"Habitacion: {self.num}")
        text.config(fg="black", bg="#D8F7F7", font=("Arial", 15, "bold"))
        text.pack(pady=4)
        f_txt=self.hotel.buscarFechaIngresoHabitacion(self.num)
        text1=ñ.Label(self.v, text=f"Fecha de ingreso: {f_txt}")
        text1.config(fg="black", bg="#D8F7F7", font=("Arial", 14))
        text1.pack(pady=3)
        text2=ñ.Label(self.v, text="Fecha de salida (aaaa-mm-dd)")
        text2.config(fg="black", bg="#D8F7F7", font=("Arial", 14))
        text2.pack(pady=3)
        self.v1=ñ.Entry(self.v, font=("Arial", 14))
        self.v1.pack(pady=3)
        boton=ñ.Button(self.v, text="Calcular", font=("Arial", 14, "bold"), command=self.calcular)
        boton.pack(pady=6)
        self.text3=ñ.Label(self.v, text="Cantidad de dias: ")
        self.text3.config(fg="black", bg="#D8F7F7", font=("Arial", 14))
        self.text3.pack(pady=3)
        self.text4=ñ.Label(self.v, text="Total: $")
        self.text4.config(fg="black", bg="#D8F7F7", font=("Arial", 14, "bold"))
        self.text4.pack(pady=3)
        self.boton1=ñ.Button(self.v, text="Registrar salida", font=("Arial", 14, "bold"), state="disabled", command=self.registrar_salida)
        self.boton1.pack(pady=8)
    def calcular(self):
        try:
            f_out=datetime.strptime(self.v1.get().strip(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "La fecha no esta en el formato solicitado")
            return
        hu=self.hab.getHuesped()
        if f_out<=hu.getFechaIngreso():
            messagebox.showerror("Error", "La fecha de salida debe ser mayor a la fecha de ingreso")
            return
        hu.setFechaSalida(f_out)
        dias=hu.calcularDias()
        total=dias*self.hab.getPrecioDia()
        self.text3.config(text=f"Cantidad de dias: {dias}")
        self.text4.config(text=f"Total: ${total:.1f}")
        self.boton1.config(state="normal")
    def registrar_salida(self):
        self.hab.setHuesped(None)
        self.hab.setDisponible(True)
        messagebox.showinfo("Mensaje", "Se ha registrado la salida del huesped")
        self.v.destroy()
class VentanaPrincipal:
    def __init__(self, hotel):
        self.hotel=hotel
        self.t=ñ.Tk()
        self.t.title("Hotel")
        self.t.geometry("420x320")
        self.t.config(bg="#D0EEFD")
        self.inicio()
    def inicio(self):
        barra=ñ.Menu(self.t)
        menu=ñ.Menu(barra, tearoff=0)
        menu.add_command(label="Consultar habitaciones", command=self.abrir_habitaciones)
        menu.add_command(label="Salida de huespedes", command=self.abrir_salida)
        barra.add_cascade(label="Menu", menu=menu)
        self.t.config(menu=barra)
        text=ñ.Label(self.t, text="Gestion de Hotel")
        text.config(fg="black", bg="white", font=("Arial", 15, "bold"))
        text.pack(pady=20)
        boton=ñ.Button(self.t, text="Consultar habitaciones", font=("Comic Sans MS", 14), command=self.abrir_habitaciones)
        boton.pack(pady=8)
        boton1=ñ.Button(self.t, text="Salida de huespedes", font=("Comic Sans MS", 14), command=self.abrir_salida)
        boton1.pack(pady=8)
    def abrir_habitaciones(self):
        VentanaHabitaciones(self.t, self.hotel)
    def abrir_salida(self):
        dato=simpledialog.askstring("Salida de huespedes", "Ingrese numero de habitacion", parent=self.t)
        if dato is None:
            return
        try:
            num=int(dato.strip())
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de numero")
            return
        if num<1 or num>10:
            messagebox.showerror("Error", "El numero de habitacion debe estar entre 1 y 10")
            return
        if not self.hotel.buscarHabitacionOcupada(num):
            messagebox.showerror("Error", "La habitacion ingresada no ha sido ocupada")
            return
        VentanaSalida(self.t, self.hotel, num)
    def ejecutar(self):
        self.t.mainloop()
if __name__=="__main__":
    hotel=Hotel()
    vp=VentanaPrincipal(hotel)
    vp.ejecutar()