import tkinter as tk
from tkinter import ttk, messagebox
from Doctor import Doctor
from Patient import Patient

class HospitalGUI:
    def __init__(self, admin, doctors, patients, discharged_patients):
        self.admin = admin
        self.doctors = doctors
        self.patients = patients
        self.discharged_patients = discharged_patients
        
        self.root = tk.Tk()
        self.root.title("Hospital Management System - v1.0")
        self.root.geometry("1100x700")
        self.root.configure(bg="#ECF0F1")
        
        # Colors
        self.colors = {
            "primary": "#2C3E50",    # Dark Blue
            "secondary": "#34495E",  # Lighter Blue
            "accent": "#27AE60",     # Emerald Green
            "background": "#ECF0F1", # Light Gray
            "text": "#2C3E50",
            "white": "#FFFFFF",
            "danger": "#E74C3C"      # Alizarin Red
        }
        
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.setup_styles()
        
        self.main_container = tk.Frame(self.root, bg=self.colors["background"])
        self.main_container.pack(fill="both", expand=True)
        
        self.show_login()

    def setup_styles(self):
        self.style.configure("Treeview", 
                             background=self.colors["white"], 
                             foreground=self.colors["text"], 
                             rowheight=25, 
                             fieldbackground=self.colors["white"])
        self.style.map("Treeview", background=[('selected', self.colors["accent"])])
        
        self.style.configure("Sidebar.TFrame", background=self.colors["primary"])
        self.style.configure("Sidebar.TButton", 
                             background=self.colors["primary"], 
                             foreground="white", 
                             borderwidth=0, 
                             font=("Segoe UI", 11))
        self.style.map("Sidebar.TButton", 
                       background=[('active', self.colors["secondary"])])

    def clear_container(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_container()
        
        login_frame = tk.Frame(self.main_container, bg=self.colors["white"], padx=40, pady=40, relief="solid", bd=1)
        login_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        tk.Label(login_frame, text="Hospital Login", font=("Segoe UI Semibold", 20), 
                 fg=self.colors["primary"], bg=self.colors["white"]).pack(pady=(0, 20))
        
        tk.Label(login_frame, text="Username", font=("Segoe UI", 10), bg=self.colors["white"]).pack(anchor="w")
        username_entry = tk.Entry(login_frame, font=("Segoe UI", 12), width=30)
        username_entry.pack(pady=(0, 15))
        
        tk.Label(login_frame, text="Password", font=("Segoe UI", 10), bg=self.colors["white"]).pack(anchor="w")
        password_entry = tk.Entry(login_frame, font=("Segoe UI", 12), width=30, show="*")
        password_entry.pack(pady=(0, 25))
        
        def attempt_login():
            if self.admin.login(username_entry.get(), password_entry.get()):
                self.show_dashboard()
            else:
                messagebox.showerror("Login Failed", "Invalid username or password")

        tk.Button(login_frame, text="LOG IN", font=("Segoe UI Bold", 11), 
                  bg=self.colors["accent"], fg="white", cursor="hand2", 
                  activebackground="#219150", borderwidth=0, padx=20, pady=10, 
                  command=attempt_login).pack(fill="x")

    def show_dashboard(self):
        self.clear_container()
        
        # Sidebar
        self.sidebar = tk.Frame(self.main_container, bg=self.colors["primary"], width=250)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        
        tk.Label(self.sidebar, text="HMS PRO", font=("Segoe UI Bold", 18), 
                 fg="white", bg=self.colors["primary"], pady=30).pack()
        
        menu_items = [
            ("Dashboard", self.show_home),
            ("Doctor Management", self.show_doctors),
            ("Patient Management", self.show_patients),
            ("Discharge Patients", self.show_discharge),
            ("Reports", self.show_reports),
            ("Admin Settings", self.show_settings),
            ("Logout", self.show_login)
        ]
        
        for text, command in menu_items:
            tk.Button(self.sidebar, text=text, font=("Segoe UI", 11), 
                      fg="white", bg=self.colors["primary"], borderwidth=0, 
                      activebackground=self.colors["secondary"], 
                      activeforeground="white", anchor="w", padx=30, pady=12, 
                      cursor="hand2", command=command).pack(fill="x")
        
        # Content Area
        self.content_frame = tk.Frame(self.main_container, bg=self.colors["background"])
        self.content_frame.pack(side="right", fill="both", expand=True, padx=30, pady=30)
        
        self.show_home()

    def show_home(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
        tk.Label(self.content_frame, text="Welcome back, Administrator", font=("Segoe UI Bold", 22), 
                 fg=self.colors["primary"], bg=self.colors["background"]).pack(anchor="w", pady=(0, 30))
        
        stats_frame = tk.Frame(self.content_frame, bg=self.colors["background"])
        stats_frame.pack(fill="x")
        
        self.create_stat_card(stats_frame, "Active Doctors", len(self.doctors), "#3498DB", 0)
        self.create_stat_card(stats_frame, "Total Patients", len(self.patients), "#2ecc71", 1)
        self.create_stat_card(stats_frame, "Discharged", len(self.discharged_patients), "#f1c40f", 2)

    def create_stat_card(self, parent, title, value, color, column):
        card = tk.Frame(parent, bg="white", padx=20, pady=20, relief="flat", bd=0)
        card.grid(row=0, column=column, padx=(0, 20), sticky="nsew")
        
        tk.Label(card, text=title, font=("Segoe UI", 11), bg="white", fg="#7F8C8D").pack(anchor="w")
        tk.Label(card, text=str(value), font=("Segoe UI Bold", 24), bg="white", fg=color).pack(anchor="w")

    def show_doctors(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
        tk.Label(self.content_frame, text="Doctor Management", font=("Segoe UI Bold", 18), 
                 fg=self.colors["primary"], bg=self.colors["background"]).pack(anchor="w", pady=(0, 20))
        
        # Buttons Frame
        btn_frame = tk.Frame(self.content_frame, bg=self.colors["background"])
        btn_frame.pack(fill="x", pady=(0, 10))
        
        tk.Button(btn_frame, text="+ Register Doctor", bg=self.colors["accent"], fg="white", 
                  font=("Segoe UI Bold", 10), borderwidth=0, padx=15, pady=8, 
                  command=self.add_doctor_dialog).pack(side="left", padx=5)

        # Table
        columns = ("id", "name", "speciality")
        tree = ttk.Treeview(self.content_frame, columns=columns, show="headings")
        tree.heading("id", text="ID")
        tree.heading("name", text="Full Name")
        tree.heading("speciality", text="Speciality")
        
        tree.column("id", width=50)
        tree.column("name", width=300)
        tree.column("speciality", width=250)
        
        for i, doc in enumerate(self.doctors):
            tree.insert("", "end", values=(i+1, doc.full_name(), doc.get_speciality()))
            
        tree.pack(fill="both", expand=True)

    def add_doctor_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Register New Doctor")
        dialog.geometry("400x500")
        dialog.configure(bg="white")
        dialog.grab_set()

        container = tk.Frame(dialog, bg="white", padx=30, pady=30)
        container.pack(fill="both", expand=True)

        tk.Label(container, text="First Name", bg="white").pack(anchor="w")
        fn = tk.Entry(container, font=("Segoe UI", 11))
        fn.pack(fill="x", pady=5)

        tk.Label(container, text="Surname", bg="white").pack(anchor="w")
        sn = tk.Entry(container, font=("Segoe UI", 11))
        sn.pack(fill="x", pady=5)

        tk.Label(container, text="Speciality", bg="white").pack(anchor="w")
        sp = tk.Entry(container, font=("Segoe UI", 11))
        sp.pack(fill="x", pady=5)

        def save():
            if fn.get() and sn.get() and sp.get():
                new_doc = Doctor(fn.get(), sn.get(), sp.get())
                self.doctors.append(new_doc)
                dialog.destroy()
                self.show_doctors()
                messagebox.showinfo("Success", "Doctor registered successfully")
            else:
                messagebox.showwarning("Incomplete", "Please fill all fields")

        tk.Button(container, text="Save Doctor", bg=self.colors["accent"], fg="white", 
                  pady=10, command=save, borderwidth=0, font=("Segoe UI Bold", 11)).pack(fill="x", pady=20)

    def show_patients(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
        tk.Label(self.content_frame, text="Patient Management", font=("Segoe UI Bold", 18), 
                 fg=self.colors["primary"], bg=self.colors["background"]).pack(anchor="w", pady=(0, 20))
        
        btn_frame = tk.Frame(self.content_frame, bg=self.colors["background"])
        btn_frame.pack(fill="x", pady=(0, 10))
        
        tk.Button(btn_frame, text="+ Add Patient", bg=self.colors["accent"], fg="white", 
                  font=("Segoe UI Bold", 10), borderwidth=0, padx=15, pady=8, 
                  command=self.add_patient_dialog).pack(side="left", padx=5)

        columns = ("id", "name", "doctor", "age", "mobile", "postcode")
        tree = ttk.Treeview(self.content_frame, columns=columns, show="headings")
        tree.heading("id", text="ID")
        tree.heading("name", text="Full Name")
        tree.heading("doctor", text="Assigned Doctor")
        tree.heading("age", text="Age")
        tree.heading("mobile", text="Mobile")
        tree.heading("postcode", text="Postcode")
        
        for i, p in enumerate(self.patients):
            tree.insert("", "end", values=(i+1, p.full_name(), p.get_doctor(), p.get_age(), p.get_mobile(), p.get_postcode()))
            
        tree.pack(fill="both", expand=True)

    def add_patient_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Patient")
        dialog.geometry("450x600")
        dialog.configure(bg="white")
        dialog.grab_set()

        container = tk.Frame(dialog, bg="white", padx=30, pady=20)
        container.pack(fill="both", expand=True)

        fields = [("First Name", "fn"), ("Surname", "sn"), ("Age", "age"), 
                  ("Mobile", "mob"), ("Postcode", "pc"), ("Symptoms", "sym")]
        entries = {}

        for label, key in fields:
            tk.Label(container, text=label, bg="white").pack(anchor="w")
            e = tk.Entry(container, font=("Segoe UI", 10))
            e.pack(fill="x", pady=(2, 8))
            entries[key] = e

        def save():
            vals = {k: v.get() for k, v in entries.items()}
            if all(vals.values()):
                new_p = Patient(vals['fn'], vals['sn'], vals['age'], vals['mob'], vals['pc'], vals['sym'])
                self.patients.append(new_p)
                dialog.destroy()
                self.show_patients()
                messagebox.showinfo("Success", "Patient added successfully")
            else:
                messagebox.showwarning("Incomplete", "Please fill all fields")

        tk.Button(container, text="Save Patient", bg=self.colors["accent"], fg="white", 
                  pady=10, command=save, borderwidth=0, font=("Segoe UI Bold", 10)).pack(fill="x", pady=10)

    def show_discharge(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
        tk.Label(self.content_frame, text="Discharge Patients", font=("Segoe UI Bold", 18), 
                 fg=self.colors["primary"], bg=self.colors["background"]).pack(anchor="w", pady=(0, 20))
        
        columns = ("id", "name", "doctor")
        tree = ttk.Treeview(self.content_frame, columns=columns, show="headings")
        tree.heading("id", text="ID")
        tree.heading("name", text="Full Name")
        tree.heading("doctor", text="Assigned Doctor")
        
        for i, p in enumerate(self.patients):
            tree.insert("", "end", values=(i+1, p.full_name(), p.get_doctor()))
            
        tree.pack(fill="both", expand=True, pady=(0, 20))

        def discharge_selected():
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Selection", "Please select a patient")
                return
            
            idx = tree.index(selected[0])
            patient = self.patients.pop(idx)
            self.discharged_patients.append(patient)
            self.show_discharge()
            messagebox.showinfo("Success", f"{patient.full_name()} has been discharged")

        tk.Button(self.content_frame, text="Discharge Selected Patient", bg=self.colors["danger"], fg="white", 
                  font=("Segoe UI Bold", 11), borderwidth=0, padx=20, pady=10, 
                  command=discharge_selected).pack()

    def show_reports(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
        tk.Label(self.content_frame, text="Hospital Management Report", font=("Segoe UI Bold", 18), 
                 fg=self.colors["primary"], bg=self.colors["background"]).pack(anchor="w", pady=(0, 20))
        
        report_text = tk.Text(self.content_frame, font=("Consolas", 10), bg="white", padx=15, pady=15)
        report_text.pack(fill="both", expand=True)
        
        content = f"HOSPITAL MANAGEMENT REPORT\n"
        content += "="*40 + "\n\n"
        content += f"Total Doctors: {len(self.doctors)}\n"
        content += f"Total Active Patients: {len(self.patients)}\n"
        content += f"Total Discharged Patients: {len(self.discharged_patients)}\n\n"
        
        content += "--- DOCTORS LIST ---\n"
        for d in self.doctors:
            content += f"- {d.full_name()} ({d.get_speciality()})\n"
            
        report_text.insert("1.0", content)
        report_text.config(state="disabled")

    def show_settings(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
        tk.Label(self.content_frame, text="Admin Settings", font=("Segoe UI Bold", 18), 
                 fg=self.colors["primary"], bg=self.colors["background"]).pack(anchor="w", pady=(0, 30))
        
        settings_frame = tk.Frame(self.content_frame, bg="white", padx=30, pady=30)
        settings_frame.pack(fill="x")
        
        # Username Update
        tk.Label(settings_frame, text="Update Username", bg="white", font=("Segoe UI Bold", 10)).pack(anchor="w")
        u_entry = tk.Entry(settings_frame, font=("Segoe UI", 11))
        u_entry.insert(0, self.admin.get_username())
        u_entry.pack(fill="x", pady=(5, 15))
        
        def save_u():
            self.admin.set_username(u_entry.get())
            messagebox.showinfo("Success", "Username updated")
            
        tk.Button(settings_frame, text="Update Username", bg=self.colors["primary"], fg="white", 
                  padx=10, pady=5, borderwidth=0, command=save_u).pack(anchor="w", pady=(0, 20))

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    # Placeholder for direct testing
    pass
