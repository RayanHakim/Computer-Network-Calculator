import tkinter as tk
from tkinter import messagebox

def tampilkan_konversi(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="KONVERSI SISTEM BILANGAN", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2c3e50").pack(pady=20)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10, "bold"), bg="white", width=12, anchor="w").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_dec = create_input("DESIMAL:")
    e_bin = create_input("BINER:")
    e_oct = create_input("OKTAL:")
    e_hex = create_input("HEKSA:")

    def update_all(event):
        widget = event.widget
        val = widget.get().strip()
        if not val: return

        try:
            # Tentukan basis berdasarkan input mana yang diketik
            if widget == e_dec: n = int(val, 10)
            elif widget == e_bin: n = int(val, 2)
            elif widget == e_oct: n = int(val, 8)
            elif widget == e_hex: n = int(val, 16)

            # Update semua field kecuali yang sedang diketik
            if widget != e_dec: e_dec.delete(0, tk.END); e_dec.insert(0, str(n))
            if widget != e_bin: e_bin.delete(0, tk.END); e_bin.insert(0, bin(n)[2:])
            if widget != e_oct: e_oct.delete(0, tk.END); e_oct.insert(0, oct(n)[2:])
            if widget != e_hex: e_hex.delete(0, tk.END); e_hex.insert(0, hex(n)[2:].upper())
        except ValueError:
            pass # Abaikan input yang tidak valid saat mengetik

    # Bind fungsi ke event "KeyRelease" agar konversi otomatis saat mengetik
    for e in [e_dec, e_bin, e_oct, e_hex]:
        e.bind("<KeyRelease>", update_all)

    tk.Label(container, text="*Ketik di salah satu kotak, yang lain akan terkonversi otomatis", 
             font=("Helvetica", 8, "italic"), bg="white", fg="#7f8c8d").pack(pady=20)