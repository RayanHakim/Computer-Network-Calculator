import tkinter as tk
from tkinter import messagebox

def tampilkan_bitwise(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="OPERASI LOGIKA & BITWISE", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#8e44ad").pack(pady=20)

    # Input Frame
    f_in = tk.Frame(container, bg="white")
    f_in.pack(pady=10)
    
    def create_input(label):
        frame = tk.Frame(f_in, bg="white")
        frame.pack(pady=5)
        tk.Label(frame, text=label, width=10, bg="white", anchor="w").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="left", padx=5)
        return entry

    e_val1 = create_input("Angka 1:")
    e_val2 = create_input("Angka 2:")

    # Output Frame
    f_res = tk.Frame(container, bg="#f8f9fa", bd=1, relief="solid", padx=20, pady=15)
    f_res.pack(pady=20, fill="x", padx=50)

    res_and = tk.Label(f_res, text="AND (&) : -", bg="#f8f9fa", font=("Courier", 10))
    res_and.pack(anchor="w")
    res_or  = tk.Label(f_res, text="OR (|)  : -", bg="#f8f9fa", font=("Courier", 10))
    res_or.pack(anchor="w")
    res_xor = tk.Label(f_res, text="XOR (^) : -", bg="#f8f9fa", font=("Courier", 10))
    res_xor.pack(anchor="w")

    def hitung_bitwise(event=None):
        try:
            v1_str = e_val1.get().strip()
            v2_str = e_val2.get().strip()
            
            if not v1_str or not v2_str: return
            
            # Mendukung input desimal
            v1 = int(v1_str)
            v2 = int(v2_str)
            
            res_and.config(text=f"AND (&) : {v1 & v2}  (Biner: {bin(v1 & v2)[2:].zfill(8)})")
            res_or.config(text=f"OR (|)  : {v1 | v2}  (Biner: {bin(v1 | v2)[2:].zfill(8)})")
            res_xor.config(text=f"XOR (^) : {v1 ^ v2}  (Biner: {bin(v1 ^ v2)[2:].zfill(8)})")
        except:
            pass

    e_val1.bind("<KeyRelease>", hitung_bitwise)
    e_val2.bind("<KeyRelease>", hitung_bitwise)