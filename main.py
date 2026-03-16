import tkinter as tk
from tkinter import ttk

# --- 1. IMPORT MODUL IT ---
from konversi_bilangan import tampilkan_konversi
from ip_calculator import tampilkan_ip_calc
from bitwise_logic import tampilkan_bitwise
from ascii_converter import tampilkan_ascii

class ComputerNetworkApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Computer-Network-Calculator")
        self.root.geometry("1150x850")
        self.root.configure(bg="#f4f7f6")

        # --- HEADER ---
        header = tk.Frame(root, bg="#2c3e50", height=100)
        header.pack(fill="x")
        tk.Label(header, text="💻 COMPUTER-NETWORK-CALCULATOR", font=("Helvetica", 20, "bold"), 
                 fg="white", bg="#2c3e50", pady=20).pack()

        # --- CONTAINER UTAMA ---
        main_container = tk.Frame(root, bg="#f4f7f6")
        main_container.pack(fill="both", expand=True)

        # --- SIDEBAR NAVIGASI (Scrollable) ---
        sidebar_canvas = tk.Canvas(main_container, bg="#f4f7f6", width=260, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=sidebar_canvas.yview)
        self.nav_frame = tk.Frame(sidebar_canvas, bg="#f4f7f6")

        self.nav_frame.bind(
            "<Configure>", 
            lambda e: sidebar_canvas.configure(scrollregion=sidebar_canvas.bbox("all"))
        )

        sidebar_canvas.create_window((0, 0), window=self.nav_frame, anchor="nw")
        sidebar_canvas.configure(yscrollcommand=scrollbar.set)
        sidebar_canvas.pack(side="left", fill="y", padx=10, pady=10)
        scrollbar.pack(side="left", fill="y")

        # Fitur Mouse Wheel Scroll agar sidebar lancar
        def _on_mousewheel(event):
            sidebar_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        sidebar_canvas.bind_all("<MouseWheel>", _on_mousewheel)

        # --- CONTENT FRAME (Area Kerja) ---
        self.content_frame = tk.Frame(main_container, bg="white", relief="flat")
        self.content_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        
        # Tampilan Awal (Welcome Screen)
        self.welcome_label = tk.Label(self.content_frame, 
                                     text="Selamat Datang di IT Toolbox, Rayan!\nLaboratorium Komputer & Jaringan siap digunakan.\nPilih modul di samping untuk memulai.", 
                                     font=("Helvetica", 12), bg="white", fg="#7f8c8d")
        self.welcome_label.place(relx=0.5, rely=0.5, anchor="center")

        # Gaya Tombol Sidebar
        self.btn_style = {"font": ("Helvetica", 9), "width": 24, "height": 1, "fg": "white", "relief": "flat", "cursor": "hand2"}
        
        self.build_menu()

    def create_category(self, title, color):
        lbl = tk.Label(self.nav_frame, text=title, font=("Helvetica", 10, "bold"), bg="#f4f7f6", fg=color, pady=10)
        lbl.pack(fill="x")
        frame = tk.Frame(self.nav_frame, bg="#f4f7f6")
        frame.pack(fill="x", padx=10)
        return frame

    def add_btn(self, parent, text, color, cmd):
        # Fungsi wrapper untuk membersihkan area tengah sebelum modul baru dibuka
        def run_cmd():
            if self.welcome_label:
                self.welcome_label.destroy()
                self.welcome_label = None
            cmd(self.content_frame)

        btn = tk.Button(parent, text=text, bg=color, **self.btn_style, command=run_cmd)
        btn.pack(pady=2)

    def build_menu(self):
        # Kategori Utama: Computer Network & IT Fundamental
        cat_it = self.create_category("💻 COMPUTER NETWORK", "#2c3e50")
        
        self.add_btn(cat_it, "Konversi Bilangan", "#2c3e50", tampilkan_konversi)
        self.add_btn(cat_it, "IP Subnetting", "#2980b9", tampilkan_ip_calc)
        self.add_btn(cat_it, "Bitwise Logic", "#8e44ad", tampilkan_bitwise)
        self.add_btn(cat_it, "ASCII Converter", "#16a085", tampilkan_ascii)

if __name__ == "__main__":
    root = tk.Tk()
    
    # --- Posisikan Window di Tengah Layar ---
    w, h = 1150, 850
    ws = root.winfo_screenwidth()
    hs = root.winfo_screenheight()
    x = (ws/2) - (w/2)
    y = (hs/2) - (h/2)
    root.geometry('%dx%d+%d+%d' % (w, h, x, y))
    
    app = ComputerNetworkApp(root)
    root.mainloop()