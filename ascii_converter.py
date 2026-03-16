import tkinter as tk
from tkinter import messagebox

def tampilkan_ascii(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="ASCII CONVERTER", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#16a085").pack(pady=20)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10, "bold"), bg="white", width=15, anchor="w").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_char = create_input("KARAKTER:")
    e_dec  = create_input("DESIMAL (INT):")
    e_bin  = create_input("BINER:")
    e_hex  = create_input("HEKSA:")

    def update_ascii(event):
        widget = event.widget
        val = widget.get().strip()
        if not val: return

        try:
            # 1. Ambil nilai integer (N) berdasarkan input
            if widget == e_char:
                if len(val) > 1: return # Hanya ambil 1 karakter
                n = ord(val)
            elif widget == e_dec:
                n = int(val)
            elif widget == e_bin:
                n = int(val, 2)
            elif widget == e_hex:
                n = int(val, 16)

            if n > 255: # Batas standard extended ASCII
                return

            # 2. Update semua field
            if widget != e_char:
                e_char.delete(0, tk.END)
                e_char.insert(0, chr(n) if 32 <= n <= 126 else "[Hidden]") 
            if widget != e_dec:
                e_dec.delete(0, tk.END)
                e_dec.insert(0, str(n))
            if widget != e_bin:
                e_bin.delete(0, tk.END)
                e_bin.insert(0, bin(n)[2:].zfill(8))
            if widget != e_hex:
                e_hex.delete(0, tk.END)
                e_hex.insert(0, hex(n)[2:].upper().zfill(2))
                
        except:
            pass

    # Bindings agar otomatis berubah saat mengetik
    for e in [e_char, e_dec, e_bin, e_hex]:
        e.bind("<KeyRelease>", update_ascii)

    tk.Label(container, text="*Ketik karakter 'A' maka muncul 65, 01000001, 41", 
             font=("Helvetica", 8, "italic"), bg="white", fg="#7f8c8d").pack(pady=20)