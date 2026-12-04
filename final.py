
import os
import tkinter as tk
from tkinter import messagebox, simpledialog
 
DB = [[], []]
 
class Contact():
    def __init__(self, name, number, profile="General"):
        self.name = name
        self.number = str(number)
        self.file = f"profile_{profile}.txt"
 
    def add(self):
        if self.number in DB[1]:
            return False
        else:
            DB[0].append(self.name)
            DB[1].append(self.number)
            self.save()
            return True
 
    def save(self):
        with open(self.file, "w", encoding="utf-8") as f:
            for i in range(len(DB[0])):
                f.write(f"{DB[0][i]}!{DB[1][i]}\n")
 
    def load(self):
        DB[0].clear()
        DB[1].clear()
        if os.path.exists(self.file):
            with open(self.file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and "!" in line:
                        name, number = line.split("!", 1)
                        DB[0].append(name)
                        DB[1].append(number)
 
    def update(self):
        if self.number in DB[1]:
            index = DB[1].index(self.number)
            DB[0][index] = self.name
 
            file_db = [[], []]
            if os.path.exists(self.file):
                with open(self.file, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and "!" in line:
                            name, number = line.split("!", 1)
                            file_db[0].append(name)
                            file_db[1].append(number)
 
            if DB != file_db:
                self.save()
                return True
        return False
 
    def delete(self):
        if self.number in DB[1]:
            index = DB[1].index(self.number)
            del DB[0][index]
            del DB[1][index]
            self.save()
            return True
        else:
            return False
 
current_profile = "General"
 
def refresh_list():
    list_box.delete(0, tk.END)
    for i in range(len(DB[0])):
        list_box.insert(tk.END, f"{DB[0][i]} - {DB[1][i]}")
 
def clear_fields():
    v_name.delete(0, tk.END)
    v_number.delete(0, tk.END)
 
def select_item(event):
    sel = list_box.curselection()
    if sel:
        text = list_box.get(sel[0])
        name, number = text.rsplit(" - ", 1)
        clear_fields()
        v_name.insert(0, name)
        v_number.insert(0, number)
 
def btn_profiles():
    global current_profile
    new = simpledialog.askstring("Profiles", "Profile name (e.g. General, Work, Family):")
    if new and new.strip():
        new = "".join(ch for ch in new.strip() if ch.isalnum() or ch in " _-")
        if not new:
            messagebox.showwarning("Warning", "Invalid profile name.")
            return
        current_profile = new
        lbl_profile.config(text=f"Active profile: {current_profile}")
        clear_fields()
        btn_read()
 
def btn_create():
    name = v_name.get().strip()
    number = v_number.get().strip()
    if not name or not number or "!" in name or "!" in number:
        messagebox.showwarning("Warning", "Enter a valid name and number (no '!').")
        return
    c = Contact(name, number, current_profile)
    if c.add():
        messagebox.showinfo("Create", "Contact created and saved.")
        clear_fields()
        refresh_list()
    else:
        messagebox.showerror("Error", "That number already exists in this profile.")
 
def btn_read():
    c = Contact("", "", current_profile)
    c.load()
    refresh_list()
 
def btn_update():
    name = v_name.get().strip()
    number = v_number.get().strip()
    if not name or not number or "!" in name:
        messagebox.showwarning("Warning", "Select or type the number and the new name (no '!').")
        return
    c = Contact(name, number, current_profile)
    if c.update():
        messagebox.showinfo("Update", "Contact updated in the file.")
        clear_fields()
        refresh_list()
    else:
        messagebox.showerror("Error", "No changes made or the number does not exist.")
 
def btn_delete():
    number = v_number.get().strip()
    if not number:
        messagebox.showwarning("Warning", "Select or type the number to delete.")
        return
    c = Contact("", number, current_profile)
    if c.delete():
        messagebox.showinfo("Delete", "Contact deleted from the file.")
        clear_fields()
        refresh_list()
    else:
        messagebox.showerror("Error", "The number does not exist in this profile.")
 
root = tk.Tk()
root.title("Activity 6 - Contacts CRUD")
root.geometry("420x560")
root.config(bg="#D0EEFD")
 
lbl_profile = tk.Label(root, text=f"Active profile: {current_profile}", fg="black", bg="white", font=("Arial", 11, "bold"), padx=10, pady=4)
lbl_profile.pack(pady=(12, 4))
 
tk.Button(root, text="Switch / Create Profile", command=btn_profiles, bg="#673AB7", fg="white", font=("Arial", 10, "bold")).pack(pady=(0, 10))
 
tk.Label(root, text="Name:", fg="black", bg="#D0EEFD", font=("Arial", 12, "bold")).pack()
v_name = tk.Entry(root, font=("Arial", 12), width=28)
v_name.pack(pady=3)
 
tk.Label(root, text="Number:", fg="black", bg="#D0EEFD", font=("Arial", 12, "bold")).pack()
v_number = tk.Entry(root, font=("Arial", 12), width=28)
v_number.pack(pady=3)
 
btn_frame = tk.Frame(root, bg="#D0EEFD")
btn_frame.pack(pady=15)
 
tk.Button(btn_frame, text="Create", command=btn_create, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), width=8).pack(side="left", padx=4)
tk.Button(btn_frame, text="Read", command=btn_read, bg="#2196F3", fg="white", font=("Arial", 10, "bold"), width=8).pack(side="left", padx=4)
tk.Button(btn_frame, text="Update", command=btn_update, bg="#FF9800", fg="white", font=("Arial", 10, "bold"), width=8).pack(side="left", padx=4)
tk.Button(btn_frame, text="Delete", command=btn_delete, bg="#F44336", fg="white", font=("Arial", 10, "bold"), width=8).pack(side="left", padx=4)
 
tk.Label(root, text="Contact List:", fg="black", bg="#D0EEFD", font=("Arial", 11, "bold")).pack()
list_box = tk.Listbox(root, width=40, height=10, font=("Arial", 11))
list_box.pack(pady=5)
list_box.bind("<<ListboxSelect>>", select_item)
 
btn_read()
root.mainloop()