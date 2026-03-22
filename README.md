# 💻 Computer Network Calculator & IT Toolbox

Sebuah aplikasi desktop komprehensif yang dirancang untuk membantu teknisi jaringan, pelajar IT, dan pengembang dalam melakukan kalkulasi teknis yang presisi. Aplikasi ini mengintegrasikan berbagai modul fundamental teknologi informasi ke dalam satu antarmuka grafis (GUI) yang elegan.

---

## 🌟 Fitur Utama (Modul IT)

Aplikasi ini menggunakan arsitektur modular yang terdiri dari:

* **🔢 Konversi Bilangan:** Melakukan konversi antara sistem bilangan Desimal, Biner, Oktal, dan Heksadesimal secara instan.
* **🌐 IP Subnetting & Calculator:** Perhitungan subnet mask, network ID, broadcast address, hingga range host IP dengan akurasi tinggi.
* **⚡ Bitwise Logic:** Simulator operasi logika biner (AND, OR, XOR, NOT, Shift) untuk pemahaman deep-level data processing.
* **🔠 ASCII Converter:** Penerjemahan karakter teks ke kode ASCII dan sebaliknya untuk kebutuhan encoding data.

---

## ✨ Fitur Antarmuka (UI/UX)
* **Modern Sidebar Navigation:** Navigasi kategori yang intuitif dengan fitur *scrollable* untuk menampung banyak modul.
* **Dynamic Work Area:** Area kerja sentral yang berganti konten secara dinamis tanpa membuka jendela baru (*Single Window Application*).
* **Responsive Layout:** Window aplikasi otomatis muncul di tengah layar pengguna dan mendukung penggunaan *Mouse Wheel* untuk navigasi sidebar.
* **Professional Palette:** Menggunakan skema warna *flat-design* (Midnight Blue, Emerald, dan Belize Hole) untuk kenyamanan visual jangka panjang.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **GUI Library:** [Tkinter](https://docs.python.org/3/library/tkinter.html)
* **Styling Engine:** Custom Tkinter Widgets & ttk Scrollbar
* **Architecture:** Modular OOP (Object-Oriented Programming)

---

## 📂 Struktur Repositori
```text
/Computer-Network-Calculator
  ├── main_app.py           <-- File utama (Entry Point)
  ├── konversi_bilangan.py  <-- Modul konversi angka
  ├── ip_calculator.py      <-- Modul subnetting jaringan
  ├── bitwise_logic.py      <-- Modul operasi bitwise
  ├── ascii_converter.py    <-- Modul konversi teks/ASCII
  └── README.md             <-- Dokumentasi proyek
