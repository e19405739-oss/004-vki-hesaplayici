import tkinter as tk

root = tk.Tk()
root.title("004 - VKİ Hesaplayıcı")
root.geometry("320x250")
tk.Label(root, text="Kilo (kg):").pack()
kilo = tk.Entry(root); kilo.pack()
tk.Label(root, text="Boy (cm):").pack()
boy = tk.Entry(root); boy.pack()
lbl = tk.Label(root, text="", font=("Arial", 11, "bold")); lbl.pack(pady=10)

def hesapla():
    k, b = float(kilo.get()), float(boy.get()) / 100
    vki = round(k / (b * b), 2)
    durum = "Zayıf" if vki < 18.5 else "Normal" if vki < 25 else "Kilolu" if vki < 30 else "Obez"
    lbl.config(text=f"VKİ: {vki} ({durum})")

tk.Button(root, text="Hesapla", command=hesapla).pack(pady=5)
root.mainloop()