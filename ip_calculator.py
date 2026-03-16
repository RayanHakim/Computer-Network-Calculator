import tkinter as tk
from tkinter import messagebox

def tampilkan_ip_calc(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="IP SUBNET & NETWORK PLANNER", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2980b9").pack(pady=20)

    # Input Frame
    f_in = tk.Frame(container, bg="white")
    f_in.pack(pady=10)
    
    tk.Label(f_in, text="IP Address:", bg="white").grid(row=0, column=0)
    e_ip = tk.Entry(f_in, width=15); e_ip.insert(0, "192.168.1.1"); e_ip.grid(row=0, column=1, padx=5)
    
    tk.Label(f_in, text="/", bg="white").grid(row=0, column=2)
    e_cidr = tk.Entry(f_in, width=3); e_cidr.insert(0, "24"); e_cidr.grid(row=0, column=3, padx=5)

    def ip_to_int(ip):
        try:
            parts = list(map(int, ip.split('.')))
            if len(parts) != 4: return None
            return (parts[0] << 24) + (parts[1] << 16) + (parts[2] << 8) + parts[3]
        except: return None

    def int_to_ip(n):
        return f"{(n >> 24) & 0xff}.{(n >> 16) & 0xff}.{(n >> 8) & 0xff}.{n & 0xff}"

    def hitung_subnet(event=None): # Tambahkan event=None agar bisa dipanggil bind
        try:
            ip_str = e_ip.get()
            cidr_str = e_cidr.get()
            
            if not ip_str or not cidr_str: return # Jangan error kalau kosong
            
            cidr = int(cidr_str)
            if not (0 <= cidr <= 32): return
            
            ip_int = ip_to_int(ip_str)
            if ip_int is None: return
            
            mask = (0xffffffff >> (32 - cidr)) << (32 - cidr) if cidr > 0 else 0
            
            net_int = ip_int & mask
            broad_int = net_int | (~mask & 0xffffffff)
            
            m_str = int_to_ip(mask)
            net_str = int_to_ip(net_int)
            broad_str = int_to_ip(broad_int)
            first_host = int_to_ip(net_int + 1)
            last_host = int_to_ip(broad_int - 1)
            
            hosts = (2 ** (32 - cidr)) - 2 if cidr < 31 else 0
            
            # Update Tampilan
            res_mask.config(text=f"Subnet Mask: {m_str}")
            res_net.config(text=f"Network ID: {net_str}")
            res_broad.config(text=f"Broadcast: {broad_str}")
            res_range.config(text=f"Usable Range: {first_host} - {last_host}", fg="#27ae60")
            res_host.config(text=f"Max Hosts: {max(0, hosts)}")
            
            info_label.config(text=f"💡 Tips Cisco:\nGunakan {net_str} sebagai alamat network,\ndan {first_host} biasanya untuk Gateway/Router.")
        except:
            pass # Biarkan saja saat user sedang mengetik setengah jalan

    # --- FITUR AUTO-UPDATE ---
    # Fungsi hitung_subnet akan dipanggil setiap kali user melepas tombol keyboard
    e_ip.bind("<KeyRelease>", hitung_subnet)
    e_cidr.bind("<KeyRelease>", hitung_subnet)

    # Tombol tetap ada sebagai cadangan (Manual Trigger)
    tk.Button(container, text="GENERATE NETWORK PLAN", bg="#2980b9", fg="white", 
              font=("Helvetica", 10, "bold"), command=hitung_subnet, pady=5).pack(pady=10)
    
    f_res = tk.Frame(container, bg="#f8f9fa", bd=1, relief="solid", padx=20, pady=10)
    f_res.pack(pady=10, fill="x", padx=50)

    res_mask = tk.Label(f_res, text="Subnet Mask: -", bg="#f8f9fa"); res_mask.pack()
    res_net = tk.Label(f_res, text="Network ID: -", bg="#f8f9fa"); res_net.pack()
    res_broad = tk.Label(f_res, text="Broadcast: -", bg="#f8f9fa"); res_broad.pack()
    res_range = tk.Label(f_res, text="Usable Range: -", font=("Helvetica", 10, "bold"), bg="#f8f9fa"); res_range.pack()
    res_host = tk.Label(f_res, text="Max Hosts: -", bg="#f8f9fa"); res_host.pack()

    info_label = tk.Label(container, text="", font=("Helvetica", 9, "italic"), bg="white", fg="#7f8c8d", justify="center")
    info_label.pack(pady=10)
    
    # Jalankan hitung sekali di awal agar saat dibuka langsung ada angka defaultnya
    hitung_subnet()